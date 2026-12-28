# SWYNEX Task 3 – Visualize Gene Expression Patterns

## 1. Project Objective
To analyze and visualize simulated gene expression data across control and comparison conditions using Python.

## 2. Dataset Information
- Source: SWYNEX-provided practice dataset.
- Dataset type: Synthetic practice data.
- Original file: `original data/practice-data.csv`
- Total records: 160
- Original columns: 5
- Unique genes: 8
- Conditions: Control and Comparison
- Missing values: 0

## 3. Tools and Libraries
- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib

## 4. Data Processing
Counts Per Million (CPM) normalization was performed using:

CPM = (Raw Count / Library Size) × 1,000,000

The normalized values were added as a new column named `normalized_count`.

## 5. Visualizations
Three visualizations were generated:
1. Normalized gene expression by condition (boxplot).
2. Gene-wise expression comparison (bar chart).
3. Gene expression heatmap.

All plots are saved in the `plots` folder.

## 6. Validation
Three validation tests were performed:
- Dataset integrity.
- CPM calculation accuracy.
- Zero library size detection.

All three tests passed. Results are saved in `validation/validation_results.csv`.

## 7. Output Files
- `working data/normalized_expression_data.csv`
- `plots/expression_by_condition.png`
- `plots/gene_wise_expression.png`
- `plots/gene_expression_heatmap.png`
- `validation/validation_results.csv`
- `notebook/gene_expression_analysis.ipynb`

## 8. Limitations
- The dataset is synthetic and intended only for practice.
- The analysis is descriptive and does not establish causation.
- No clinical or experimental conclusions can be drawn.
- The results depend on the supplied practice dataset.

## 9. Reproducibility
Open the Jupyter notebook using VS Code and run the cells in sequence. Ensure the required Python libraries are installed and the supplied dataset is available in the specified folder structure.