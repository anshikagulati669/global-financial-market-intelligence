import os
import pandas as pd
import matplotlib.pyplot as plt

# Read Master Dataset
df = pd.read_csv("data/processed/master_market_data.csv")

# Convert Date
df["Date"] = pd.to_datetime(df["Date"])

# Markets to display
markets = [
    "Gold",
    "Bitcoin",
    "Nifty50",
    "SP500",
    "Crude_Oil"
]

plt.figure(figsize=(14,7))

for market in markets:

    temp = df[df["Market"] == market]

    plt.plot(
        temp["Date"],
        temp["Close"],
        label=market,
        linewidth=2
    )

plt.title("Global Market Price Trends", fontsize=18)

plt.xlabel("Year")

plt.ylabel("Closing Price")

plt.legend()

plt.grid(True)

plt.tight_layout()

plt.savefig("images/market_trends.png")

plt.show()