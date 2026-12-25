
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "dataset" / "processed" / "ai_tool_usage_cleaned.xlsx"
reports_dir = BASE_DIR / "reports"
reports_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_excel(file_path)

# Column names
tool_col = "Which Ai tools do you use most often?"
purpose_col = "What do you mainly used Ai tools for?"
frequency_col = "How often do you use AI Tools?"
factor_col = "What matters most when choosing AI tool"

# 1. AI tool vs purpose
tool_purpose = pd.crosstab(df[tool_col], df[purpose_col])

print("\nAI TOOL VS PURPOSE")
print(tool_purpose)

tool_purpose.to_csv(reports_dir / "tool_vs_purpose.csv")

tool_purpose.plot(kind="bar", stacked=True, figsize=(12, 7))
plt.title("AI Tool Categories vs Usage Purpose")
plt.xlabel("AI Tool Category")
plt.ylabel("Number of Respondents")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(reports_dir / "tool_vs_purpose.png")
plt.close()


# 2. AI tool vs usage frequency
tool_frequency = pd.crosstab(df[tool_col], df[frequency_col])

print("\nAI TOOL VS USAGE FREQUENCY")
print(tool_frequency)

tool_frequency.to_csv(reports_dir / "tool_vs_frequency.csv")

tool_frequency.plot(kind="bar", stacked=True, figsize=(12, 7))
plt.title("AI Tool Categories vs Usage Frequency")
plt.xlabel("AI Tool Category")
plt.ylabel("Number of Respondents")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(reports_dir / "tool_vs_frequency.png")
plt.close()


# 3. AI tool vs selection factor
tool_factor = pd.crosstab(df[tool_col], df[factor_col])

print("\nAI TOOL VS SELECTION FACTOR")
print(tool_factor)

tool_factor.to_csv(reports_dir / "tool_vs_selection_factor.csv")

print("\nRELATIONSHIP ANALYSIS COMPLETED!")
