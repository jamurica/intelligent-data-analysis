"""Download a bounded, reproducible sample of the Lichess Fishnet Parquet data."""

import gzip
import hashlib
import io
from itertools import chain
import json
import re
from pathlib import Path
from tempfile import NamedTemporaryFile
from time import sleep
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq


DATASET = "Lichess/fishnet-evals"
SOURCE = f"https://huggingface.co/datasets/{DATASET}"
REVISION = "1b6d7c91ddef44ec89efe64e47a2e313b7648ece"
PERIODS = ("2019_03", "2022_03", "2024_10", "2025_03")
SEED = 42
WINDOW_ROWS = 4096
EDGE_ROWS = 256
ROWS_PER_WINDOW = 75
MAX_BYTES = 64 * 2**20
SAMPLE = Path(__file__).resolve().with_name("data") / "fishnet_sample.jsonl.gz"


class HTTPRangeFile(io.RawIOBase):
    """Expose a Parquet shard to PyArrow using an explicit byte budget."""

    def __init__(self, url, byte_limit):
        super().__init__()
        self.url = url
        self.byte_limit = byte_limit
        self.bytes_read = 0
        self.bytes_requested = 0
        self.offset = 0
        _, self.size = self.fetch(0, 3)

    def fetch(self, start, end):
        length = end - start + 1
        request = Request(self.url, headers={
            "Range": f"bytes={start}-{end}", "Accept-Encoding": "identity",
        })
        for attempt in range(3):
            if self.bytes_requested + length > self.byte_limit:
                raise ValueError("The sample download would exceed the 64 MiB transfer budget.")
            self.bytes_requested += length
            try:
                with urlopen(request, timeout=30) as response:
                    content_range = response.headers.get("Content-Range", "")
                    match = re.fullmatch(rf"bytes {start}-{end}/(\d+)", content_range)
                    if response.status != 206 or not match:
                        raise ValueError("The server did not return the requested byte range.")
                    payload = response.read(length)
                    self.bytes_read += len(payload)
                    if len(payload) != length:
                        raise OSError("Incomplete Parquet range response.")
                    return payload, int(match[1])
            except HTTPError as exc:
                if attempt == 2 or (exc.code != 429 and exc.code < 500):
                    raise
            except (URLError, OSError):
                if attempt == 2:
                    raise
            sleep(2**attempt)

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.offset

    def seek(self, offset, whence=io.SEEK_SET):
        if whence not in (io.SEEK_SET, io.SEEK_CUR, io.SEEK_END):
            raise ValueError("Invalid seek origin.")
        position = (0, self.offset, self.size)[whence] + offset
        if position < 0:
            raise ValueError("Negative seek position.")
        self.offset = position
        return self.offset

    def read(self, size=-1):
        remaining = self.size - self.offset
        length = remaining if size < 0 else min(size, remaining)
        if length <= 0:
            return b""
        payload, file_size = self.fetch(self.offset, self.offset + length - 1)
        if file_size != self.size:
            raise ValueError("The Parquet shard changed size during the download.")
        self.offset += length
        return payload


def sample_period(period, rng, byte_limit):
    filename = f"standard_rated_{period}.parquet"
    with HTTPRangeFile(f"{SOURCE}/resolve/{REVISION}/{filename}", byte_limit) as source:
        parquet = pq.ParquetFile(source, pre_buffer=False)
        schema = parquet.schema_arrow
        columns = {"fen": pa.string(), "cp": pa.int32(), "mate": pa.int32()}
        if any(schema.field(name).type != dtype for name, dtype in columns.items()):
            raise ValueError(f"Unexpected schema in {filename}.")

        # Skip the first and last row groups to sample an interior, complete group.
        row_group = int(rng.integers(1, parquet.num_row_groups - 1))
        table = parquet.read_row_group(row_group, columns=list(columns), use_threads=False)

    window_count = table.num_rows // WINDOW_ROWS
    offsets = np.concatenate([
        window * WINDOW_ROWS + EDGE_ROWS + np.sort(rng.choice(
            WINDOW_ROWS - 2 * EDGE_ROWS, size=ROWS_PER_WINDOW, replace=False,
        ))
        for window in range(window_count)
    ])
    rows = table.take(offsets).to_pylist()
    for row, offset in zip(rows, offsets, strict=True):
        row["period"] = period
        row["window"] = int(offset // WINDOW_ROWS)

    fragment = {
        "period": period, "file": filename, "row_group": row_group,
        "rows_read": table.num_rows, "windows": window_count, "sampled_rows": len(rows),
        "range_bytes": source.bytes_read, "requested_bytes": source.bytes_requested,
    }
    return rows, fragment


def main():
    if SAMPLE.exists():
        print(f"Using the existing sample at data/{SAMPLE.name}.")
    else:
        rng = np.random.default_rng(SEED)
        records, fragments = [], []
        budget_left = MAX_BYTES
        for period in PERIODS:
            rows, fragment = sample_period(period, rng, budget_left)
            records.extend(rows)
            fragments.append(fragment)
            budget_left -= fragment["requested_bytes"]
            print(f"{period}: {len(rows):,} sampled records from row group {fragment['row_group']}, "
                  f"{fragment['range_bytes'] / 2**20:.2f} MiB transferred", flush=True)

        manifest = {
            "dataset": DATASET, "source": SOURCE, "license": "CC0-1.0", "revision": REVISION,
            "seed": SEED, "row_group_columns": ["fen", "cp", "mate"], "window_rows": WINDOW_ROWS,
            "edge_rows": EDGE_ROWS, "rows_per_window": ROWS_PER_WINDOW, "sampled_rows": len(records),
            "rows_read": sum(fragment["rows_read"] for fragment in fragments),
            "range_bytes": sum(fragment["range_bytes"] for fragment in fragments),
            "byte_limit": MAX_BYTES, "fragments": fragments,
        }
        SAMPLE.parent.mkdir(parents=True, exist_ok=True)
        temporary = NamedTemporaryFile(dir=SAMPLE.parent, prefix=".fishnet-", delete=False)
        temporary_path = Path(temporary.name)
        try:
            with temporary as raw:
                with gzip.GzipFile(fileobj=raw, mode="wb", filename="", mtime=0) as compressed:
                    with io.TextIOWrapper(compressed, encoding="utf-8", newline="\n") as output:
                        for item in chain(({"manifest": manifest},), records):
                            output.write(json.dumps(item, separators=(",", ":")) + "\n")
            temporary_path.replace(SAMPLE)
        finally:
            temporary_path.unlink(missing_ok=True)

    with SAMPLE.open("rb") as sample:
        print("Raw sample SHA-256:", hashlib.file_digest(sample, "sha256").hexdigest())


if __name__ == "__main__":
    main()
