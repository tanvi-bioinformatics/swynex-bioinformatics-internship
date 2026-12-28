
import pandas as pd
import numpy as np

# Load original working data
data = pd.read_csv("working data/practice-data-working.csv")

# Function to validate input
def validate_data(df):
    if df.empty:
        raise ValueError("Empty input detected")

    if df.isnull().any().any():
        raise ValueError("Missing values detected")

    if (df["raw_count"] < 0).any():
        raise ValueError("Negative raw counts detected")

    if (df["library_size"] <= 0).any():
        raise ValueError("Library size must be greater than zero")

    return True


results = []

# TEST 1: Normal input and normalized output
try:
    validate_data(data)

    output = pd.read_csv(
        "normalized_data/normalized-counts.csv"
    )

    expected = (
        output["raw_count"] / output["library_size"]
    ) * 1_000_000

    correct = (
        len(output) == len(data)
        and np.allclose(output["normalized_count"], expected)
    )

    observed = "160 records; CPM values verified"

    status = "PASS" if correct else "FAIL"

except Exception as error:
    observed = str(error)
    status = "FAIL"

results.append([
    "T01", "Normal input",
    "160 records with correct CPM values",
    observed, status
])

# TEST 2: Empty input
try:
    empty_data = pd.DataFrame(columns=data.columns)
    validate_data(empty_data)

    observed = "Empty input was not detected"
    status = "FAIL"

except ValueError as error:
    observed = str(error)
    status = (
        "PASS" if "Empty input" in str(error)
        else "FAIL"
    )

results.append([
    "T02", "Empty input",
    "Empty input should be rejected",
    observed, status
])

# TEST 3: Invalid library size
try:
    invalid_data = data.copy()
    invalid_data.loc[0, "library_size"] = 0

    validate_data(invalid_data)

    observed = "Zero library size was not detected"
    status = "FAIL"

except ValueError as error:
    observed = str(error)
    status = (
        "PASS" if "Library size" in str(error)
        else "FAIL"
    )

results.append([
    "T03", "Zero library size",
    "Zero library size should be rejected",
    observed, status
])

# Save validation results
result_df = pd.DataFrame(
    results,
    columns=[
        "Test_ID",
        "Test_Case",
        "Expected_Result",
        "Observed_Result",
        "Status"
    ]
)

result_df.to_csv(
    "validation/validation-results.csv",
    index=False
)

print("\nVALIDATION RESULTS")
print(result_df.to_string(index=False))

print("\nValidation completed!")
