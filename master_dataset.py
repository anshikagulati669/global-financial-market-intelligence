import os
import pandas as pd

INPUT_FOLDER = "data/processed"
OUTPUT_FILE = "data/processed/master_market_data.csv"

all_data = []

print("=" * 60)
print("CREATING MASTER DATASET")
print("=" * 60)

for file in os.listdir(INPUT_FOLDER):

    if file.endswith(".csv") and file != "master_market_data.csv":

        market = file.replace(".csv", "")

        print(f"Reading {market}")

        df = pd.read_csv(os.path.join(INPUT_FOLDER, file))

        df["Market"] = market

        all_data.append(df)

master_df = pd.concat(all_data, ignore_index=True)

master_df.to_csv(OUTPUT_FILE, index=False)

print("\n✅ Master Dataset Created Successfully!")

print(f"Total Rows : {len(master_df)}")
print(f"Total Markets : {master_df['Market'].nunique()}")

print("\nSaved as:")
print(OUTPUT_FILE)