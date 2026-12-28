# SWYNEX Bioinformatics Internship – Task 1

## Project Title
Select Licensed Dataset – Data Provenance and Validation

## 1. Objective
To inspect the supplied synthetic gene expression dataset, create a working copy, document its provenance, and perform validation tests to check data quality.

## 2. Dataset Information
- Dataset: practice-data.csv
- Source: Supplied by SWYNEX.
- Type: Synthetic gene expression dataset.
- Total records: 160
- Total columns: 5

## 3. Folder Structure
- `original data/` – Contains the original dataset and data dictionary.
- `working data/` – Contains the working copy of the dataset.
- `validation/` – Contains validation results and the original validation template.
- `evidence/` – Contains screenshots of the three validation tests.
- `inspect_data.py` – Python script for initial data inspection.
- `validate_data.py` – Python script for validation testing.
- `data-provenance.md` – Documents dataset source, assumptions, processing, and limitations.
- `README.md` – Project overview and execution instructions.

## 4. Requirements
- Python 3.14
- Pandas library

## 5. Setup
Install Pandas using:

`pip install pandas`

## 6. Execution
Run these commands from the Task 1 folder:

`python inspect_data.py`

`python validate_data.py`

## 7. Validation Summary

Three validation cases were performed:

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Empty input | PASS |
| T03 | Negative raw count | PASS |

All three test cases produced the expected results.

## 8. Output Files
- `working data/practice-data-working.csv`
- `validation/validation-results.csv`
- Screenshots stored in `evidence/`

## 9. Limitations
- The dataset is synthetic and intended for educational purposes only.
- It does not represent real biological or patient data.
- No clinical conclusions or biological interpretations were made.
- No external dataset licence was supplied or independently verified.

## 10. Reproducibility
The workflow was performed locally using Python and Pandas. The original dataset was retained unchanged, and validation tests were performed using separate test data.

The scripts, working dataset, validation results, and evidence screenshots are included in this project folder.