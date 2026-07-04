import pandas as pd
import matplotlib.pyplot as plt

# Load master dataset
df = pd.read_csv("data/processed/master_market_data.csv")

# Convert Date
df["Date"] = pd.to_datetime(df["Date"])

# Initial investment
INITIAL_INVESTMENT = 100000

markets = df["Market"].unique()

plt.figure(figsize=(15,8))

for market in markets:

    temp = df[df["Market"] == market].copy()

    temp = temp.sort_values("Date")

    # Skip empty datasets
    if temp.empty:
        continue

    # First closing price
    first_price = temp["Close"].iloc[0]

    # Investment value over time
    temp["Investment_Value"] = (
        temp["Close"] / first_price
    ) * INITIAL_INVESTMENT

    plt.plot(
        temp["Date"],
        temp["Investment_Value"],
        linewidth=2,
        label=market
    )

plt.title(
    "Growth of ₹1,00,000 Investment Across Financial Markets",
    fontsize=18,
    weight="bold"
)

plt.xlabel("Year", fontsize=12)
plt.ylabel("Investment Value (₹)", fontsize=12)

plt.legend(
    bbox_to_anchor=(1.02,1),
    loc="upper left"
)

plt.grid(True, alpha=0.3)

plt.tight_layout()

plt.savefig(
    "images/04_investment_growth.png",
    dpi=300
)

plt.show()