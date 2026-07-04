import os
import yfinance as yf

# Create output folder
output_folder = "data/raw"
os.makedirs(output_folder, exist_ok=True)

# Financial assets
assets = {
    "Gold": "GC=F",
    "Silver": "SI=F",
    "Crude_Oil": "CL=F",
    "Natural_Gas": "NG=F",
    "Nifty50": "^NSEI",
    "Sensex": "^BSESN",
    "Bank_Nifty": "^NSEBANK",
    "SP500": "^GSPC",
    "Nasdaq": "^IXIC",
    "Dow_Jones": "^DJI",
    "USD_INR": "INR=X",
    "Bitcoin": "BTC-USD",
    "Ethereum": "ETH-USD",
    "India_VIX": "^INDIAVIX"
}

print("=" * 60)
print("Downloading Financial Market Data...")
print("=" * 60)

for name, ticker in assets.items():
    try:
        print(f"Downloading {name}...")

        data = yf.download(
            ticker,
            start="2015-01-01",
            end="2026-12-31",
            progress=False,
            auto_adjust=False
        )

        file_path = os.path.join(output_folder, f"{name}.csv")
        data.to_csv(file_path)

        print(f"✔ {name} saved successfully.")

    except Exception as e:
        print(f"❌ Error downloading {name}: {e}")

print("\nAll downloads completed!")