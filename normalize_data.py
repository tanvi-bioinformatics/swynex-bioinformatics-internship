
import pandas as pd
import os

# Step 1: Read working dataset
data = pd.read_csv("working data/practice-data-working.csv")

print("Dataset loaded successfully!")
print("Total records:", len(data))

# Step 2: Check required columns
required_columns = [
    "sample_id",
    "gene_id",
    "condition",
    "raw_count",
    "library_size"
]

for column in required_columns:
    if column not in data.columns:
        raise ValueError(f"Missing column: {column}")

# Step 3: Check missing values
if data[required_columns].isnull().any().any():
    raise ValueError("Missing values detected")

# Step 4: Check raw counts
if (data["raw_count"] < 0).any():
    raise ValueError("Negative raw counts detected")

# Step 5: Check library sizes
if (data["library_size"] <= 0).any():
    raise ValueError("Invalid library size detected")

# Step 6: Calculate CPM
data["normalized_count"] = (
    data["raw_count"] / data["library_size"]
) * 1_000_000

# Step 7: Inspect zero counts
zero_count = (data["raw_count"] == 0).sum()

print("Number of zero raw counts:", zero_count)

# Step 8: Create output folder if needed
os.makedirs("normalized_data", exist_ok=True)

# Step 9: Save normalized counts
data.to_csv(
    "normalized_data/normalized-counts.csv",
    index=False
)

print("\nFirst five normalized records:")
print(data.head())

print("\nNormalization completed successfully!")
print("Output saved successfully!")

