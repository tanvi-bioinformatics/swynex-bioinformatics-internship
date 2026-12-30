# Task 4 – Gene Expression Analysis (Simulated)

## 1. Project Overview
This project analyses simulated gene expression data containing 160 records, 8 unique genes and two experimental conditions: control and comparison.

## 2. Input Data
- Dataset: practice-data.csv
- Source: Supplied internship practice dataset.
- Original input data was preserved without modification.
- A separate working copy was created.

## 3. Assumptions and Decisions
- The supplied dataset was treated as simulated gene expression data.
- Each record represents a gene measurement associated with a sample and condition.
- Raw counts were normalized using Counts Per Million (CPM).
- Average CPM was calculated separately for each gene under both conditions.
- Bar plots were used to compare average expression patterns.
- The original dataset was retained unchanged.

## 4. Validation
- Total records: 160
- Missing values: 0
- Duplicate sample IDs: 0
- Negative raw counts: 0
- Invalid library sizes: 0
- Unique genes: 8
- Control records: 85
- Comparison records: 75

## 5. Results
Average normalized expression was compared across the two conditions.

Five genes showed higher average CPM in the comparison condition, while three showed higher average CPM in the control condition.

## 6. Limitations
- The dataset is simulated and may not represent real biological behaviour.
- Only eight genes were analysed.
- The dataset contains unequal numbers of records across conditions.
- No biological replicates or experimental metadata were independently verified.
- CPM normalization does not account for every possible source of technical variation.
- No statistical significance testing was performed.
- The observed differences cannot establish biological or causal relationships.

## 7. Output Files
- working_data.csv
- normalized_expression.csv
- gene_expression_comparison.csv
- gene_expression_comparison.png

## 8. Conclusion
The project successfully loaded, validated and normalized the simulated gene expression dataset. Average CPM values were compared between control and comparison conditions, and a bar graph was generated to demonstrate the expression patterns.