
import pandas as pd

# Load Dataset
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

# 1. First 5 rows
print("\n--- FIRST 5 ROWS ---")
print(df.head())

# 2. Last 5 rows
print("\n--- LAST 5 ROWS ---")
print(df.tail())

# 3. Dataset Shape
print("\n--- DATASET SHAPE ---")
print(df.shape)

# 4. Dataset Information
print("\n--- DATASET INFO ---")
df.info()

# 5. Column Names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# 6. Data Types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# 7. Missing Values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 8. Total Missing Values
print("\n--- TOTAL MISSING VALUES ---")
print(df.isnull().sum().sum())

# 9. Statistical Summary
print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())

# 10. Duplicate Rows
print("\n--- DUPLICATES ---")
print(df.duplicated().sum())
