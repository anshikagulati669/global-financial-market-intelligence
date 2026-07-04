import os
import pandas as pd

# Folders
INPUT_FOLDER = "data/cleaned"
OUTPUT_FOLDER = "data/processed"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

print("=" * 60)
print("FEATURE ENGINEERING")
print("=" * 60)

for file in os.listdir(INPUT_FOLDER):

    if file.endswith(".csv"):

        print(f"\nProcessing {file}")

        path = os.path.join(INPUT_FOLDER, file)

        df = pd.read_csv(path)

        # Convert Date
        df["Date"] = pd.to_datetime(df["Date"])

        # Sort
        df = df.sort_values("Date")

        # Daily Price Change
        df["Price_Change"] = df["Close"] - df["Open"]

        # Daily Return %
        df["Daily_Return"] = df["Close"].pct_change() * 100

        # Daily Volatility
        df["Volatility"] = df["High"] - df["Low"]

        # Moving Averages
        df["MA_7"] = df["Close"].rolling(7).mean()

        df["MA_30"] = df["Close"].rolling(30).mean()

        df["MA_50"] = df["Close"].rolling(50).mean()

        # Target Variable
        # 1 = Market Up
        # 0 = Market Down

        df["Target"] = (
            df["Close"].shift(-1) > df["Close"]
        ).astype(int)

        # Remove missing values
        df = df.dropna()

        # Save
        output = os.path.join(OUTPUT_FOLDER, file)

        df.to_csv(output, index=False)

        print(f"✓ {file} completed")

print("\nAll datasets processed successfully!")