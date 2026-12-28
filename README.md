
# SWYNEX Bioinformatics Internship – Task 2

## Project Title
Normalize Expression Data

## 1. Objective
To normalize synthetic gene expression counts using library-size normalization (CPM) and inspect zero raw counts.

## 2. Dataset Information
- Input: practice-data.csv
- Source: Supplied by SWYNEX
- Dataset type: Synthetic gene expression data
- Total records: 160
- Total fields: 5

## 3. Tools Used
- Python 3.14
- Pandas
- NumPy
- Visual Studio Code

## 4. Normalization Method

Counts Per Million (CPM):

CPM = (Raw Count / Library Size) × 1,000,000

The normalized_count column contains the calculated CPM values.

## 5. Workflow
1. Read the working dataset.
2. Check required columns and missing values.
3. Validate raw counts and library sizes.
4. Calculate CPM values.
5. Inspect zero raw counts.
6. Save normalized counts as a CSV file.
7. Validate the output using three test cases.

## 6. Zero Count Inspection
- Total records: 160
- Zero raw counts detected: 0

## 7. Validation
- T01: Normal input – PASS
- T02: Empty input – PASS
- T03: Zero library size – PASS

Detailed results are available in validation/validation-results.csv.

## 8. Output
normalized_data/normalized-counts.csv

## 9. Assumptions
- Raw counts must be non-negative.
- Library sizes must be greater than zero.
- Required input fields must be present.
- Original input values are retained.
- CPM is calculated independently for each record using its supplied library size.

## 10. Limitations
- The dataset is synthetic and intended for educational use.
- CPM normalization does not account for all biological or technical biases.
- No clinical or biological conclusions should be drawn.
- No external dataset licence was supplied or independently verified.

## 11. Reproducibility
Run the following commands from the Task 2 folder:

python normalize_data.py
python validate_task2.py

The original dataset is preserved separately from the working and normalized outputs.
