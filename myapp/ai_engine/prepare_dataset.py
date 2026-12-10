
import pandas as pd
from pathlib import Path

# Get folder location
BASE_DIR = Path(__file__).resolve().parent

# Original dataset
file_path = BASE_DIR / "dataset" / "repositorio.csv"

# Read CSV
df = pd.read_csv(file_path, encoding='cp1252', low_memory=False)

print("Original records:", len(df))

# Select final study records
df = df[df['excluFINAL'] == 0].copy()

print("Final study records:", len(df))

# Select required columns
data = df[
    [
        'tposueñosem',
        'tpofsueñosem',
        'tpopantallatotalhstrimmed',
        'somno01pdss'
    ]
].copy()

# Convert values into numbers
for col in data.columns:
    data[col] = pd.to_numeric(data[col], errors='coerce')

# Remove records with missing values
data = data.dropna()

# Keep valid ranges
data = data[
    (data['tposueñosem'] > 0) &
    (data['tposueñosem'] <= 24) &
    (data['tpofsueñosem'] > 0) &
    (data['tpofsueñosem'] <= 24) &
    (data['tpopantallatotalhstrimmed'] >= 0) &
    (data['tpopantallatotalhstrimmed'] <= 24) &
    (data['somno01pdss'].isin([0, 1]))
].copy()

# Create average weekly sleep duration
data['avg_sleep_hours'] = (
    (data['tposueñosem'] * 5) +
    (data['tpofsueñosem'] * 2)
) / 7

# Calculate weekend sleep difference
data['weekend_sleep_difference'] = (
    data['tpofsueñosem'] - data['tposueñosem']
)

# Rename screen time
data['screen_time_hours'] = data[
    'tpopantallatotalhstrimmed'
]

# Set prediction label
data['daytime_sleepiness'] = data['somno01pdss'].astype(int)

# Keep only AI input and output columns
final_data = data[
    [
        'avg_sleep_hours',
        'weekend_sleep_difference',
        'screen_time_hours',
        'daytime_sleepiness'
    ]
].copy()

# Save cleaned dataset
output_path = BASE_DIR / "dataset" / "fatigue_training_data.csv"

final_data.to_csv(output_path, index=False)

# Display results
print("\n========== CLEANED DATASET ==========")

print("Total records:", len(final_data))

print("\nFirst five records:")
print(final_data.head())

print("\nDaytime sleepiness distribution:")
print(final_data['daytime_sleepiness'].value_counts())

print("\nSaved successfully:")
print(output_path)

print("\nDATASET PREPARATION COMPLETED")
