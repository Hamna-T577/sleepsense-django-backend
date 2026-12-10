
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

file_path = BASE_DIR / "dataset" / "repositorio.csv"

df = pd.read_csv(file_path, encoding='cp1252', low_memory=False)

# Check final selection
print("\n========== FINAL SELECTION ==========")

print(df['excluFINAL'].value_counts(dropna=False))

final_data = df[df['excluFINAL'] == 0].copy()

print("\nRecords where excluFINAL = 0:", len(final_data))

print("Unique participant codes:",
      final_data['Código'].nunique())

# Check target labels
print("\n========== SLEEPNINESS LABELS ==========")

print(final_data['somno01pdss'].value_counts(dropna=False))

# Compare labels with Resultado
print("\n========== RESULT AND LABEL COMPARISON ==========")

print(pd.crosstab(
    final_data['somno01pdss'],
    final_data['Resultado'],
    dropna=False
))

# Check sleep and screen time columns
columns = [
    'tposueñosem',
    'tposueñosemTRIMMED',
    'tpofsueñosem',
    'tposueñofsemTRIMMED',
    'tpopantallatotalhs',
    'tpopantallatotalhstrimmed'
]

print("\n========== FINAL DATA VALUES ==========")

for col in columns:

    values = pd.to_numeric(final_data[col], errors='coerce')

    print("\nColumn:", col)
    print("Missing:", values.isnull().sum())
    print("Minimum:", values.min())
    print("Maximum:", values.max())
    print("Average:", values.mean())

    print("\nPercentiles:")
    print(values.describe(
        percentiles=[0.01, 0.05, 0.50, 0.95, 0.99]
    ))

# Check negative sleep duration
print("\n========== NEGATIVE SLEEP VALUES ==========")

for col in ['tposueñosem', 'tpofsueñosem']:

    values = pd.to_numeric(final_data[col], errors='coerce')

    print(col, "Negative values:", (values < 0).sum())

print("\n========== CHECK COMPLETED ==========")
