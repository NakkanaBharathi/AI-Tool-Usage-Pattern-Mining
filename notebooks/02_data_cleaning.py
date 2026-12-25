
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# File paths
input_file = BASE_DIR / "dataset" / "raw" / "ai_tool_usage.xlsx"
output_folder = BASE_DIR / "dataset" / "processed"

output_folder.mkdir(parents=True, exist_ok=True)

# Load original dataset
df = pd.read_excel(input_file)

print("Original shape:", df.shape)

# 1. Remove completely empty columns
df = df.dropna(axis=1, how="all")

# 2. Remove exact duplicate rows
duplicate_count = df.duplicated().sum()
df = df.drop_duplicates()

print("Duplicates removed:", duplicate_count)
print("Cleaned shape:", df.shape)

# 3. Check missing values
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# 4. Save cleaned dataset
output_file = output_folder / "ai_tool_usage_cleaned.xlsx"
df.to_excel(output_file, index=False)

# Also save a CSV version for future SQL analysis
csv_file = output_folder / "ai_tool_usage_cleaned.csv"
df.to_csv(csv_file, index=False)

print("\nCleaned Excel saved:", output_file)
print("Cleaned CSV saved:", csv_file)

print("\nData cleaning completed successfully!")
