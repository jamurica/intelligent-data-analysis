# Intelligent Data Analysis II

Tasks 1, 3, and 5 use the instructor's Jupyter notebooks. Task 7 and the additional Task 7.2 are individual projects.

| Task | Topic | Notebook | Main libraries | Status |
|---|---|---|---|---|
| 1 | Matrix and vector operations | [Matrices and vectors](Task_1_Matrix_and_vector_operations/Matrices_and_vectors.ipynb) | NumPy | Implemented and verified |
| 3 | Binary classification | [Binary classification](Task_3_Binary_classification/Binary_classification.ipynb) | NumPy, Matplotlib, TensorFlow/Keras, h5py | Implemented and verified |
| 5 | Function approximation | [Function approximation](Task_5_Function_approximation/Function%20approximation.ipynb) | NumPy, Matplotlib, TensorFlow/TF-Keras, h5py | Implemented and verified |
| 7 | Image inpainting using convolutional autoencoders | [Image inpainting](Task_7_Image_inpainting/Image_inpainting.ipynb) | NumPy, Matplotlib, TensorFlow/Keras, h5py | Implemented and verified |
| 7.2 | Neural networks for chess position evaluation | [Chess position evaluation](Task_7_2_Chess_evaluation/Chess_evaluation.ipynb) | NumPy, Matplotlib, TensorFlow/Keras, python-chess | Implemented and verified |

## Setup on Windows

Use 64-bit Python 3.13 and the CPU build of TensorFlow. The supplied notebook metadata lists Python 3.11.7 for Task 1 and Python 3.10.8 for Tasks 3 and 5.

Run these commands from the repository root in PowerShell.

```powershell
py -3.13 -m venv Part2/.venv
.\Part2\.venv\Scripts\python.exe -m pip install -r Part2/requirements.txt
.\Part2\.venv\Scripts\python.exe -m pip check
```

If the Python launcher selects an inaccessible Microsoft Store alias, use a direct path to Python 3.13. The existing Part 1 environment can also create the new environment with `.\.venv\Scripts\python.exe -m venv Part2/.venv`.

In VS Code, use the Python and Jupyter extensions. For Tasks 1, 3, 7, and 7.2, open the notebook, choose **Select Kernel → Python Environments**, and select `Part2/.venv/Scripts/python.exe`. The working directory should be the notebook's own directory so the code can resolve relative paths. IPykernel provides the kernel, and nbformat and nbclient support notebook validation and command-line execution.

Task 3 downloads IMDb and saves its prepared arrays and model locally. The source archives and optional handbook are kept locally in `_incoming_part2/`.

### Task 5 kernel

The supplied example reloads an H5 model saved with the `mse` loss alias. TF-Keras supports this reload in compatibility mode. Register its kernel from the repository root. [Keras compatibility mode](https://keras.io/guides/migrating_to_keras_3/)

```powershell
.\Part2\.venv\Scripts\python.exe -m ipykernel install --sys-prefix `
    --name ida-part2-task5 --display-name "Python (IDA II Task 5)" `
    --env TF_USE_LEGACY_KERAS 1
```

Task 5 downloads Boston Housing and writes to the supplied model and array filenames. Make a local copy of its task directory under `.tmp/` to preserve the originals. Open the copy in VS Code and choose **Select Kernel → Jupyter Kernels → Python (IDA II Task 5)**.

### Task 7 image inpainting

The notebook includes saved outputs from CPU training and all 18 test comparisons. Use **Run All** with the standard Part 2 kernel to train and evaluate both models. The notebook uses `Part2/.keras/` as the default cache when it exists. Keras downloads any missing datasets. Training saves local weights in the task's `outputs/` directory. Git ignores the cache, `outputs/`, and `_incoming_task7/`.

### Task 7.2 chess position evaluation

The notebook includes saved CPU training and test results for both networks and the material baselines. Use the standard Part 2 kernel after installing the chess dependencies and preparing the bounded local Fishnet sample. [Task 7.2 setup and data provenance](Task_7_2_Chess_evaluation/README.md)
