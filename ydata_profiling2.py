import pandas as pd
from ydata_profiling import ProfileReport

# Part 1: Data Exploration with Pandas
df = pd.read_csv("Tunisair_flights_dataset.csv")

# Preview first rows
print("=== First 5 Rows ===")
print(df.head(), "\n")

# Dataset info
print("=== General Info ===")
print(df.info(), "\n")

# Missing values
print("=== Missing Values Per Column ===")
print(df.isnull().sum(), "\n")

# Summary statistics
print("=== Summary Statistics ===")
print(df.describe(include="all"), "\n")

#  Part 2: Data Exploration with ydata-profiling
profile = ProfileReport(df, title="Tunisair Flights Dataset Profiling", explorative=True)
profile.to_file("Tunisair_flights_report.html")

print("✅ Profiling report generated: Tunisair_flights_report.html")
print("You can open it in your browser to explore correlations, missing values, and outliers.")


