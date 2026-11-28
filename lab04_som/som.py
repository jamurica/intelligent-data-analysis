"""Kompresja obrazów w skali szarości za pomocą sieci konkurencyjnej WTA."""

import argparse
import csv
from pathlib import Path

import matplotlib
import numpy as np
from PIL import Image

matplotlib.use("Agg")
from matplotlib import pyplot as plt


NEURON_COUNTS = (4, 8, 16, 32, 64, 128, 256)


def split_frames(image):
    """Zwraca ramki 2 × 2 w kolejności wierszowej."""
    height, width = image.shape
    return image.reshape(height // 2, 2, width // 2, 2).transpose(0, 2, 1, 3).reshape(-1, 4)


def train(patterns, count, epochs, learning_rate, seed):
    rng = np.random.default_rng(seed)
    weights = rng.uniform(-1, 1, (count, 4))
    weights /= np.linalg.norm(weights, axis=1, keepdims=True)
    used = np.zeros(count, dtype=bool)
    for _ in range(epochs):
        for pattern in patterns:
            winner = int(np.argmax(weights @ pattern))
            # Aktualizacja przesuwa reprezentanta w stronę wzorca na sferze jednostkowej.
            updated = weights[winner] + learning_rate * (pattern - weights[winner])
            weights[winner] = updated / np.linalg.norm(updated)
            used[winner] = True
    return weights[used]


def encode(image, count, *, epochs=20, learning_rate=0.2, q=10, seed=0):
    """Zwraca skwantowany słownik oraz indeksy i skwantowane normy ramek."""
    frames = split_frames(image).astype(np.float64)
    norms = np.linalg.norm(frames, axis=1)
    nonzero = norms > 0
    patterns = frames[nonzero] / norms[nonzero, None]
    indices = np.zeros(len(frames), dtype=np.int64)
    levels = np.rint(norms / q).astype(np.int64)
    if not len(patterns):
        # Jedyny wpis pozwala użyć tego samego dekodera dla czarnego obrazu.
        return np.zeros((1, 4), dtype=np.int8), indices, levels

    weights = train(patterns, count, epochs, learning_rate, seed)
    indices[nonzero] = np.argmax(patterns @ weights.T, axis=1)
    dictionary = np.rint(127 * weights).astype(np.int8)
    return dictionary, indices, levels


def decode(dictionary, indices, levels, shape, q):
    height, width = shape
    frames = (q * levels[:, None]) * (dictionary[indices].astype(np.float64) / 127)
    image = frames.reshape(height // 2, width // 2, 2, 2).transpose(0, 2, 1, 3)
    return np.clip(np.rint(image.reshape(shape)), 0, 255).astype(np.uint8)


def measure(original, restored, dictionary, levels):
    index_bits = (len(dictionary) - 1).bit_length()
    level_bits = int(levels.max()).bit_length()
    compressed_bits = 8 * dictionary.size + len(levels) * (index_bits + level_bits)
    mse = np.mean((original.astype(np.float64) - restored) ** 2)
    psnr = float(10 * np.log10(255**2 / mse)) if mse else float("inf")
    return {
        "neurony_k": len(dictionary),
        "bity_na_indeks": index_bits,
        "bity_na_norme": level_bits,
        "bity_oryginalu": 8 * original.size,
        "bity_po_kompresji": compressed_bits,
        "cr": 8 * original.size / compressed_bits,
        "mse": float(mse),
        "psnr_db": psnr,
    }


def run_experiment(image, output):
    # Nowy katalog chroni komplet wcześniejszych wyników przed nadpisaniem.
    output.mkdir(parents=True, exist_ok=False)
    rows = []
    for count in NEURON_COUNTS:
        dictionary, indices, levels = encode(image, count)
        restored = decode(dictionary, indices, levels, image.shape, q=10)
        rows.append({"neurony_k0": count, **measure(image, restored, dictionary, levels)})
        Image.fromarray(restored).save(output / f"rekonstrukcja_k{count}.png")

    with (output / "wyniki.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    fig, ax = plt.subplots(layout="constrained")
    finite_rows = [row for row in rows if np.isfinite(row["psnr_db"])]
    ax.scatter([row["psnr_db"] for row in finite_rows], [row["cr"] for row in finite_rows])
    for row in finite_rows:
        ax.annotate(str(row["neurony_k0"]), (row["psnr_db"], row["cr"]),
                    xytext=(5, 4), textcoords="offset points")
    if len(finite_rows) < len(rows):
        ax.text(0.02, 0.02, "PSNR = ∞ dla K₀: " + ", ".join(
            str(row["neurony_k0"]) for row in rows if not np.isfinite(row["psnr_db"])
        ), transform=ax.transAxes)
    ax.set(xlabel="PSNR [dB]", ylabel="Stopień kompresji CR",
           title="Kompresja SOM–WTA (etykiety: początkowa liczba neuronów)")
    ax.grid(alpha=0.3)
    fig.savefig(output / "cr_psnr.png", dpi=150)
    plt.close(fig)


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--obraz", type=Path, default=here / "cameraman.png")
    parser.add_argument("--wyniki", type=Path, default=here / "wyniki_cameraman")
    args = parser.parse_args()
    if args.wyniki.exists():
        parser.error(f"Katalog wyników już istnieje: {args.wyniki}")
    with Image.open(args.obraz) as source:
        if source.size != (128, 128):
            parser.error("Obraz musi mieć rozdzielczość 128 × 128 px.")
        image = np.asarray(source.convert("L"))
    run_experiment(image, args.wyniki)


if __name__ == "__main__":
    main()
