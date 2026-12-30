import pandas as pd
import os

# Define file paths
input_file = "input/original data/practice-data.csv"

# Load dataset
data = pd.read_csv(input_file)

# Display basic information
print("Gene Expression Dataset Loaded Successfully!")

print("\nFirst 5 Records:")
print(data.head())

print("\nDataset Shape:")
print(data.shape)

print("\nColumn Names:")
print(data.columns.tolist())

print("\nMissing Values:")
print(data.isnull().sum())

# Save working copy
os.makedirs("output", exist_ok=True)

data.to_csv("output/working_data.csv", index=False)

print("\nWorking copy saved successfully!")





# Dataset Validation

print("\n--- DATASET VALIDATION ---")

# Check duplicate sample IDs
print("\nDuplicate sample IDs:")
print(data["sample_id"].duplicated().sum())

# Check negative raw counts
print("\nNegative raw counts:")
print((data["raw_count"] < 0).sum())

# Check zero or negative library sizes
print("\nInvalid library sizes:")
print((data["library_size"] <= 0).sum())

# Check conditions
print("\nConditions present:")
print(data["condition"].value_counts())

# Check unique genes
print("\nNumber of unique genes:")
print(data["gene_id"].nunique())

print("\nValidation completed!")





# Gene Expression Normalization

data["CPM"] = (
    data["raw_count"] / data["library_size"]
) * 1000000

print("\n--- NORMALIZED GENE EXPRESSION ---")

print(data[["gene_id", "condition", "raw_count", "CPM"]].head(10))

# Save normalized results
data.to_csv("output/normalized_expression.csv", index=False)

print("\nNormalized expression data saved successfully!")






# Compare Gene Expression Between Conditions

print("\n--- GENE EXPRESSION COMPARISON ---")

expression_summary = data.groupby(
    ["gene_id", "condition"]
)["CPM"].mean().unstack()

print(expression_summary)

# Save comparison results
expression_summary.to_csv(
    "output/gene_expression_comparison.csv"
)

print("\nGene expression comparison saved successfully!")




# Gene Expression Visualization

import matplotlib.pyplot as plt

expression_summary.plot(
    kind="bar",
    figsize=(12, 6),
    width=0.8
)

plt.title("Gene Expression Comparison Between Conditions")
plt.xlabel("Gene ID")
plt.ylabel("Average Expression (CPM)")
plt.xticks(rotation=45)
plt.legend(title="Condition")
plt.tight_layout()

plt.savefig("plots/gene_expression_comparison.png", dpi=300)

plt.show()

print("\nGene expression graph saved successfully!")



# Final Output Validation

print("\n--- FINAL OUTPUT VALIDATION ---")

import os

files_to_check = [
    "output/working_data.csv",
    "output/normalized_expression.csv",
    "output/gene_expression_comparison.csv",
    "plots/gene_expression_comparison.png"
]

for file in files_to_check:
    if os.path.exists(file):
        print(file, "- PASSED")
    else:
        print(file, "- FAILED")

print("\nFinal validation completed!")

