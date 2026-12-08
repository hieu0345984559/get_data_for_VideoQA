# VideoQA Dataset Directory

This directory contains the datasets used for the Patch Parallel VideoQA research project.

## Installation

To use these datasets in the main project, follow the instructions below.

### Step 1. Download the Data

Clone or download the `load_data_VideoQA` repository:

```bash
git clone https://github.com/hieu0345984559/load_data_VideoQA.git
```

### Step 2. Move the Data Folder

After obtaining the datasets, copy the entire `data/` directory from this repository into the root directory of the main project.

The main project repository is:

https://github.com/hieu0345984559/Path_Parallel_VideoQA

The resulting directory structure should look like this:

```text
Path_Parallel_VideoQA/
│
├── assets/
├── model/
├── pretrained_model/
│
├── source_code/
│   └── state.py
│
├── data/
│   ├── AGQA/
│   ├── NExT-QA/
│   ├── STAR/
│   └── Env-QA/
│
├── .gitignore
└── README.md
```

**Important:** The `data/` directory must be placed directly in the root directory of `Path_Parallel_VideoQA`, not inside `source_code/`, `model/`, or another subdirectory.

### Step 3. Verify the Installation

Navigate to the main project directory and execute:

```bash
python source_code/state.py
```

The project will automatically detect the available dataset directories and display a numbered list.

Select the dataset you want to use by entering its corresponding number.

## Important Notes

- This directory is intended to be used by the main VideoQA project.
- Dataset files should remain local and should not be uploaded to the main source-code repository.
- The actual dataset contents and folder names depend on the downloaded dataset packages.
- Make sure the required dataset files are present before starting model training.

For more information, visit the main project:

https://github.com/hieu0345984559/Path_Parallel_VideoQA


