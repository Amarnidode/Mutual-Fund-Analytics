import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

csv_files = list(DATA_DIR.glob("*.csv"))

for file in csv_files:
    print("=" * 100)
    print(f"FILE : {file.name}")

    df = pd.read_csv(file)

    print("\nSHAPE")
    print(df.shape)

    print("\nDTYPES")
    print(df.dtypes)

    print("\nHEAD")
    print(df.head())

    print("\nMISSING VALUES")
    print(df.isnull().sum())

    print("\nDUPLICATES")
    print(df.duplicated().sum())

print("\nData ingestion completed.")