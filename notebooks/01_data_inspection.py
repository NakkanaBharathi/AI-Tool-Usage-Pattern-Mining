
import pandas as pd

# Load Excel dataset
df = pd.read_excel("./dataset/raw/ai_tool_usage.xlsx")

# Display first five rows
print("\nFIRST FIVE ROWS:")
print(df.head())

# Dataset dimensions
print("\nDATASET SHAPE:")
print(df.shape)

# Column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# Data types and non-null counts
print("\nDATASET INFORMATION:")
df.info()

# Missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Duplicate rows
print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())
