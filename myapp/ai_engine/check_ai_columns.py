
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

file_path = BASE_DIR / "dataset" / "repositorio.csv"

df = pd.read_csv(file_path, encoding='cp1252', low_memory=False)

print("\n========== DATASET ROWS ==========")
print("Total rows:", len(df))

print("\n========== UNIQUE PARTICIPANTS ==========")
print("Unique codes:", df['Código'].nunique())

# Important AI columns
columns = [
    'edad',
    'tposueñosem',
    'tpofsueñosem',
    'tpopantallatotalhs',
    'somno01pdss'
]

for col in columns:

    print("\n==========", col, "==========")

    print("Missing:", df[col].isnull().sum())

    if col == 'somno01pdss':
        print(df[col].value_counts(dropna=False))

    else:
        values = pd.to_numeric(df[col], errors='coerce')

        print("Minimum:", values.min())
        print("Maximum:", values.max())
        print("Average:", values.mean())

        print("First 10 values:")
        print(values.head(10).tolist())


# Check dataset selection columns
flags = [
    'datoscompletoDEMOG',
    'datoscompletoSUENO',
    'datoscompletoPANTALLAS',
    'excSUENOpantallas',
    'excluidos',
    'missingnotas',
    'excluFINAL'
]

print("\n========== DATASET SELECTION COLUMNS ==========")

for col in flags:

    print("\n", col)

    print(df[col].value_counts(dropna=False))


print("\n========== CHECK COMPLETED ==========")
