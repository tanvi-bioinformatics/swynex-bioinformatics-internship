
# Normalization Report – Task 2

## 1. Introduction
This project demonstrates library-size normalization of a synthetic gene expression dataset supplied for the SWYNEX Bioinformatics Internship.

## 2. Input Dataset
- File: practice-data.csv
- Records: 160
- Fields: 5
- Data type: Synthetic gene expression counts

## 3. Methodology
Counts Per Million (CPM) was used to normalize raw expression counts.

Formula:

CPM = (Raw Count / Library Size) × 1,000,000

The calculation was performed for every record using its corresponding library size.

## 4. Results
- Total records processed: 160
- Normalized output records: 160
- Zero raw counts detected: 0
- Output file: normalized_data/normalized-counts.csv

## 5. Validation Results

| Test | Expected Result | Observed Result | Status |
|---|---|---|---|
| Normal input | Correct CPM values | CPM values verified | PASS |
| Empty input | Reject empty dataset | Empty input detected | PASS |
| Zero library size | Reject invalid library size | Invalid library size detected | PASS |

Detailed results and screenshots are included in the validation and evidence folders.

## 6. Interpretation
The normalized output provides CPM values that account for differences in the supplied library sizes. No zero raw counts were observed in the input dataset.

## 7. Limitations
This is a synthetic educational dataset. CPM normalization alone does not remove all technical or biological biases and should not be treated as clinical or experimental evidence.

## 8. Conclusion
The 160 records were successfully normalized using CPM. The three validation cases passed, and the normalized counts were saved as a separate CSV output.
