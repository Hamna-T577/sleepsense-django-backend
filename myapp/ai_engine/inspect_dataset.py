import pandas as pd
from pathlib import Path

# Get dataset location
BASE_DIR = Path(__file__).resolve().parent

file_path = BASE_DIR / "dataset" / "repositorio.csv"

# Read CSV file
df = pd.read_csv(file_path, low_memory=False, encoding='cp1252')
# Display dataset information
print("\n========== DATASET INFORMATION ==========")

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

# Display column names
print("\n========== COLUMN NAMES ==========")

for col in df.columns:
    print(col)

# Display first 5 records
print("\n========== FIRST 5 RECORDS ==========")

print(df.head().to_string())

# Check missing values
print("\n========== MISSING VALUES ==========")

print(df.isnull().sum().sort_values(ascending=False).head(25))

# Check duplicate records
print("\n========== DUPLICATE RECORDS ==========")

print("Duplicates:", df.duplicated().sum())

# Check possible fatigue/sleepiness labels
print("\n========== SLEEPNINESS LABELS ==========")

for col in df.columns:
    if any(word in col.lower() for word in
           ['somno', 'pdss', 'sleepiness', 'fatigue']):
        print("\nColumn:", col)

        print(df[col].value_counts(dropna=False).head(20))

print("\n========== INSPECTION COMPLETED ==========")
