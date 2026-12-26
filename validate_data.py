
import pandas as pd

# Read the working dataset
data = pd.read_csv("working data/practice-data-working.csv")

# Check whether data is empty
if len(data) > 0:
    print("T01: Normal input")
    print("Expected: Dataset should pass")
    print("Observed: Dataset contains", len(data), "records")
    print("Result: PASS")
else:
    print("T01: Normal input")
    print("Result: FAIL")



# T02: Empty input test

# Create an empty test dataset
empty_data = pd.DataFrame(columns=data.columns)

# Check whether it is empty
if empty_data.empty:
    print("\nT02: Empty input")
    print("Expected: Empty dataset should be detected")
    print("Observed: Dataset is empty")
    print("Result: PASS")
else:
    print("Result: FAIL")



# T03: Constraint violation test

# Create a copy of the original working data
test_data = data.copy()

# Insert an invalid negative count
test_data.loc[0, "raw_count"] = -10

# Check for negative values
if (test_data["raw_count"] < 0).any():
    print("\nT03: Constraint violation")
    print("Expected: Negative count should be detected")
    print("Observed: Negative count detected")
    print("Result: PASS")
else:
    print("Result: FAIL")

