
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load cleaned dataset
file_path = BASE_DIR / "dataset" / "processed" / "ai_tool_usage_cleaned.xlsx"

df = pd.read_excel(file_path)

# Question 1: Most popular AI tools
tool_column = "Which Ai tools do you use most often?"

tool_counts = df[tool_column].value_counts()

print("\n1. MOST POPULAR AI TOOLS")
print(tool_counts)

# Bar chart
plt.figure(figsize=(10, 6))

tool_counts.plot(kind="bar")

plt.title("Most Popular AI Tools")
plt.xlabel("AI Tool Category")
plt.ylabel("Number of Respondents")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig(BASE_DIR / "reports" / "most_popular_ai_tools.png")
plt.close()


# Question 2: AI usage frequency
frequency_column = "How often do you use AI Tools?"

frequency_counts = df[frequency_column].value_counts()

print("\n2. AI USAGE FREQUENCY")
print(frequency_counts)

plt.figure(figsize=(8, 5))

frequency_counts.plot(kind="bar")

plt.title("AI Tool Usage Frequency")
plt.xlabel("Usage Frequency")
plt.ylabel("Number of Respondents")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig(BASE_DIR / "reports" / "ai_usage_frequency.png")
plt.close()
