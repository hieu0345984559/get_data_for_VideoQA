# Load Data for VideoQA

A dataset preparation repository for the **Patch Parallel VideoQA** research project.

This repository provides a centralized location for obtaining the datasets required for Video Question Answering experiments.

The downloaded datasets are intended to be used by the main research repository:

**Main Project:** https://github.com/hieu0345984559/Path_Parallel_VideoQA

---

## Table of Contents

- [Overview](#overview)
- [Repository Structure](#repository-structure)
- [Available Datasets](#available-datasets)
  - [AGQA v2](#1-agqa-v2)
  - [NExT-QA](#2-next-qa)
  - [STAR](#3-star)
  - [Env-QA](#4-env-qa)
- [How to Obtain the Data](#how-to-obtain-the-data)
- [Using the Data in the Main Project](#using-the-data-in-the-main-project)
- [Important Notes](#important-notes)

---

## Overview

Video Question Answering (VideoQA) is a research task that requires a model to understand video content and answer natural-language questions about it.

This repository is designed to help prepare the datasets required for VideoQA experiments.

It separates large dataset files from the main source-code repository, allowing developers to maintain a lightweight codebase while storing datasets locally.

The repository focuses on four VideoQA datasets:

1. AGQA v2
2. NExT-QA
3. STAR
4. Env-QA

---

## Repository Structure

```text
load_data_VideoQA/
│
├── data/
│   └── README.md
│
├── get_data.py
│
└── README.md
```

### `data/`

The destination directory for the prepared datasets.

Each dataset is organized into its own subdirectory.

### `get_data.py`

The Python script responsible for the dataset preparation and retrieval workflow.

Use this script to obtain the datasets supported by the repository.

### `README.md`

Documentation describing the repository, available datasets, and instructions for using the downloaded data.

---

## Available Datasets

### 1. AGQA v2

**Dataset Name:** Action Genome Question Answering v2

AGQA v2 is a Video Question Answering dataset designed to evaluate a model's ability to reason about actions, objects, and relationships in videos.

Main research focus:

- Temporal reasoning
- Spatial relationships
- Object interactions
- Action understanding
- Compositional reasoning

It is useful for investigating how models understand interactions between entities across video frames.

### 2. NExT-QA

**Dataset Name:** Natural and Explainable Topical Video Question Answering

NExT-QA focuses on reasoning about events and actions in videos.

Main research focus:

- Causal reasoning
- Temporal reasoning
- Descriptive understanding
- Understanding relationships between events

The dataset includes multiple-choice questions, making it particularly suitable for evaluating VideoQA models that predict one answer from a set of candidates.

### 3. STAR

**Dataset Name:** Situated Reasoning

STAR is a VideoQA dataset designed to evaluate reasoning about situations and interactions in video environments.

Main research focus:

- Situated reasoning
- Spatial understanding
- Temporal understanding
- Interaction reasoning
- Predicting outcomes from observed situations

It provides an additional evaluation setting for models that need to reason about different aspects of video content.

### 4. Env-QA

**Dataset Name:** Environment Question Answering

Env-QA focuses on questions involving environments and events in video-based scenarios.

Main research focus:

- Environment understanding
- Spatial context
- Temporal information
- Reasoning about dynamic environments

It provides an additional dataset for investigating how models interpret video scenes and their surrounding context.

---

## How to Obtain the Data

### Step 1. Clone the Repository

```bash
git clone https://github.com/hieu0345984559/load_data_VideoQA.git
```

### Step 2. Enter the Repository

```bash
cd load_data_VideoQA
```

### Step 3. Run the Data Preparation Script

```bash
python get_data.py
```

Follow the instructions displayed by the script.

The available dataset preparation options depend on the implementation of `get_data.py`.

### Step 4. Check the Data Directory

After dataset preparation, the intended directory structure is:

```text
load_data_VideoQA/
│
├── data/
│   ├── AGQA/
│   ├── NExT-QA/
│   ├── STAR/
│   └── Env-QA/
│
├── get_data.py
└── README.md
```

The exact files and subdirectories depend on the dataset packages and preparation process.

---

## Using the Data in the Main Project

After obtaining the datasets, copy the entire `data/` directory into the root directory of the main project.

Main project:

https://github.com/hieu0345984559/Path_Parallel_VideoQA

The resulting structure should be:

```text
Path_Parallel_VideoQA/
│
├── assets/
├── model/
├── pretrained_model/
├── source_code/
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

Run the following command from the main project directory:

```bash
python source_code/state.py
```

The project will detect the available datasets and allow you to select the dataset for your experiment.

---

## Important Notes

- This repository separates dataset preparation from the main model implementation.
- Large dataset files are intended to remain outside the main GitHub source-code repository.
- The main project uses a local `data/` directory.
- Dataset availability depends on the preparation process and the required source files.
- Users must comply with the original dataset licenses and usage conditions.
- This repository is intended to support research and experimentation in Video Question Answering.

---

## Related Repository

**Patch Parallel VideoQA**

https://github.com/hieu0345984559/Path_Parallel_VideoQA

The main repository contains the model architecture, source code, and experimental development for the Patch Parallel VideoQA research project.


