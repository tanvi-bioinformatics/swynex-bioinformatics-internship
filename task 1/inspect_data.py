
import pandas as pd

# Read the original dataset
data = pd.read_csv("original data/practice-data.csv")

# Display basic information
print("Total rows:", len(data))

print("Total columns:", len(data.columns))

print("\nColumn names:")
print(data.columns)

# Display first five rows
print("\nFirst five records:")
print(data.head())

# Check missing values
print("\nMissing values:")
print(data.isnull().sum())

# Save a working copy
data.to_csv("working data/practice-data-working.csv", index=False)

print("\nWorking copy created successfully!")
