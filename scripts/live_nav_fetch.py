import requests
import pandas as pd
from pathlib import Path

OUTPUT_DIR = Path("data/raw/nav")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

schemes = {
    "HDFC_Top100_Direct": 125497,
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_LargeCap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

for scheme_name, code in schemes.items():

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        nav_df = pd.DataFrame(data["data"])

        filename = OUTPUT_DIR / f"{scheme_name}.csv"

        nav_df.to_csv(filename, index=False)

        print(f"Saved {scheme_name}")

    else:
        print(f"Failed {scheme_name}")