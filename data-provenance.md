# Data Provenance – Task 1

## 1. Dataset Source
- Dataset name: practice-data.csv
- Source: Supplied by SWYNEX for the Bioinformatics Internship.
- Dataset type: Synthetic gene expression practice dataset.
- Purpose: Educational data inspection and validation.
- No external biological or patient data was used.

## 2. Dataset Description
The dataset contains 160 records and 5 columns.

| Column | Description |
|---|---|
| sample_id | Unique identifier for each sample |
| gene_id | Identifier for the gene |
| condition | Experimental condition (control or comparison) |
| raw_count | Raw gene expression count |
| library_size | Total number of reads in the sample |

## 3. Initial Data Inspection
The original dataset was inspected using Python and Pandas.

- Total records: 160
- Total columns: 5
- Missing values: 0
- Duplicate records: 0
- Negative raw counts: 0
- Zero library sizes: 0

## 4. Assumptions
- The dataset is synthetic and intended only for educational use.
- Sample IDs are expected to be unique.
- Raw counts must be non-negative integers.
- Library sizes must be positive.
- Condition labels are retained as supplied.
- Original column names and values are preserved.

## 5. Data Processing
- The original CSV was kept unchanged.
- A working copy was created in the Working Data folder.
- Validation tests were performed on the working data and separate test copies.
- Artificial test cases were used to check empty input and negative raw counts.
- No original biological data values were intentionally modified.

## 6. Limitations
- The dataset is synthetic and does not represent real biological samples.
- No biological interpretation or differential gene expression analysis was performed.
- No external dataset licence was supplied or independently verified.

## 7. Reproducibility
The workflow was performed locally using Python 3.14 and Pandas.

The original dataset, working copy, validation script, validation results, and screenshots are retained in the Task 1 folder.