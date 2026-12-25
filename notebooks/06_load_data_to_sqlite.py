
import pandas as pd
import sqlite3
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load cleaned dataset
csv_file = BASE_DIR / "dataset" / "processed" / "ai_tool_usage_cleaned.csv"

df = pd.read_csv(csv_file)

# Create database folder
database_dir = BASE_DIR / "database"
database_dir.mkdir(parents=True, exist_ok=True)

# Database connection
db_path = database_dir / "ai_tool_usage.db"
connection = sqlite3.connect(db_path)

# Load dataframe into SQLite
df.to_sql(
    "ai_tool_usage",
    connection,
    if_exists="replace",
    index=False
)

print("Data successfully loaded into SQLite!")

# Verify records
result = pd.read_sql_query(
    "SELECT COUNT(*) AS total_records FROM ai_tool_usage",
    connection
)

print(result)

connection.close()
