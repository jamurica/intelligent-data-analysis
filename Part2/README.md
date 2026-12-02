# Intelligent Data Analysis II

The tasks use the instructor's Jupyter notebooks. The table follows the original assignment numbering.

| Task | Topic | Notebook | Main libraries | Status |
|---|---|---|---|---|
| 1 | Matrix and vector operations | [Matrices and vectors](Task_1_Matrix_and_vector_operations/Matrices_and_vectors.ipynb) | NumPy | Implemented and verified |
| 3 | Binary classification | [Binary classification](Task_3_Binary_classification/Binary_classification.ipynb) | NumPy, Matplotlib, TensorFlow/Keras, h5py | Implemented and verified |
| 5 | Function approximation | [Function approximation](Task_5_Function_approximation/Function%20approximation.ipynb) | NumPy, Matplotlib, TensorFlow/Keras, h5py | Template imported |

## Setup on Windows

Use 64-bit Python 3.13 and the CPU build of TensorFlow. The supplied notebook metadata lists Python 3.11.7 for Task 1 and Python 3.10.8 for Tasks 3 and 5.

Run these commands from the repository root in PowerShell.

```powershell
py -3.13 -m venv Part2/.venv
.\Part2\.venv\Scripts\python.exe -m pip install -r Part2/requirements.txt
.\Part2\.venv\Scripts\python.exe -m pip check
```

If the Python launcher selects an inaccessible Microsoft Store alias, use a direct path to Python 3.13. The existing Part 1 environment can also create the new environment with `.\.venv\Scripts\python.exe -m venv Part2/.venv`.

In VS Code, use the Python and Jupyter extensions. Open the notebook, choose **Select Kernel → Python Environments**, and select `Part2/.venv/Scripts/python.exe`. The working directory should be the notebook's own directory so the supplied code can resolve relative paths. IPykernel provides the kernel, and nbformat and nbclient support notebook validation and command-line execution.

Task 3 downloads IMDb and saves its prepared arrays and model locally. Task 5 downloads Boston Housing and writes to the supplied model and array filenames. Run Task 5 from a local copy of its directory, such as a copy under the repository's `.tmp/` directory, to preserve the original files. The source archives and optional handbook are kept locally in `_incoming_part2/`.

The pinned Keras version raises a deserialization error when it reloads an H5 model saved with the `mse` loss alias. Task 5 reloads its model for prediction only. Passing `compile=False` to that `load_model` call is the proposed compatibility fix, pending approval.
