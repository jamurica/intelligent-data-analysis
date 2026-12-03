# Neural Networks for Chess Position Evaluation

Task 7.2 is an independent Intelligent Data Analysis II project. A multilayer perceptron (MLP) and a convolutional neural network (CNN) learn to approximate signed Stockfish evaluations from the same $8\times8\times18$ board tensor. The experiment compares them with raw and calibrated material counting, studies errors by remaining material and advantage, and displays predictions for actual test positions. [Notebook with saved outputs](Chess_evaluation.ipynb)

## Run on Windows

Set up the [Part 2 environment](../README.md#setup-on-windows) first. From the repository root in PowerShell, run the following commands with the Part 2 interpreter.

```powershell
$part2Python = '.\Part2\.venv\Scripts\python.exe'
& $part2Python -m pip install python-chess==1.999 chess==1.11.2 pyarrow==26.0.1
& $part2Python -m pip check
& $part2Python 'Part2/Task_7_2_Chess_evaluation/download_sample.py'
```

PyArrow is used by the downloader. It reuses `data/fishnet_sample.jsonl.gz` when the sample already exists. In VS Code, select `Part2/.venv/Scripts/python.exe` as the kernel, then choose **Restart Kernel and Run All**. The notebook rebuilds `data/positions.jsonl.gz`, retrains both models on CPU, and writes model weights and `training_history.json` under `outputs/`. Git ignores these generated files.

## Data provenance

The Lichess Fishnet snapshot is CC0-1.0 at revision `1b6d7c91ddef44ec89efe64e47a2e313b7648ece`. Each selected standard-rated row supplies a FEN and a signed Stockfish `cp` or `mate` value from White's perspective. The notebook uses only the FEN to construct model inputs. [Dataset documentation at the pinned revision](https://huggingface.co/datasets/Lichess/fishnet-evals/blob/1b6d7c91ddef44ec89efe64e47a2e313b7648ece/README.md)

| Acquisition detail | Verified run |
|:---|:---|
| Source month and Parquet row group | 2019-03 (13), 2022-03 (419), 2024-10 (5), 2025-03 (325) |
| Transfer | 43.71 MiB via HTTP byte ranges, with a 64 MiB cap |
| Fields and row count read from Parquet | `fen`, `cp`, `mate` from 4,194,304 rows |
| Uniform draw entering the filters | 76,800 rows, 75 per sampled window |
| Filtered or merged rows | 5,187 mates, 4,093 scores outside ±1,000 cp, 5,459 cross-split placement rows, 852 duplicates, 0 invalid or incomplete rows |
| Eligible positions outside the final quotas | 11,209 |
| Final unique positions | 50,000 total, split 40,000 / 5,000 / 5,000 |
| Seed | 42 |

Within each source month, 4,096-row windows are assigned to one split each. The 256 unused rows at each edge create gaps between sampled windows. Eligible rows with piece placements shared across splits are excluded. The first four FEN fields define a unique position, with the lower median observed `cp` retained for duplicates. The three splits have disjoint placements. Game IDs are unavailable, so related positions can still span splits. Restricting the sample to four row groups and removing shared placements can shift the distribution of positions, and Stockfish evaluations vary by version and analysis quality.

SHA-256 of the saved compressed files

| File | SHA-256 |
|:---|:---|
| `fishnet_sample.jsonl.gz` | `1c936f99b27aab1b8598c3aa35b1f5d6b97c2ef11d8a6c7bacfb416a403df687` |
| `positions.jsonl.gz` | `e13b79947f33e31ebfba0c4ec7fca30cac23953f485e9647a9a27b5e008f4a79` |

## Saved results

Errors use pawn evaluation units (`cp / 100`). Both networks used Adam, MSE and the same early stopping rule. See the notebook for the timing, learning curves, validation checks and examples.

| Method | Test MAE | Test RMSE | Test $R^2$ |
|:---|---:|---:|---:|
| Material | 2.073 | 2.956 | 0.428 |
| Calibrated material | 2.066 | 2.946 | 0.431 |
| MLP | 2.154 | 3.003 | 0.409 |
| CNN | 2.029 | 2.816 | 0.481 |

On this split, the CNN reduced MAE by 2.1% over raw material counting. On 770 equal-material positions with a Stockfish advantage of at least one pawn unit in either direction, both networks improved on the two material baselines. The experiments cover numeric scores within ±10 pawn units. The `evaluate_position(fen)` demonstration gives static estimates for a board. Tactical accuracy can degrade outside the sampled distribution, and forced-mate prediction is outside the training target.
