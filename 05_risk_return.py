import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("data/processed/master_market_data.csv")

# Keep only important markets
selected_markets = [
    "Gold",
    "Silver",
    "Crude_Oil",
    "Bitcoin",
    "Ethereum",
    "Nifty50",
    "Sensex",
    "SP500"
]

df = df[df["Market"].isin(selected_markets)]

# Calculate Risk and Return
summary = (
    df.groupby("Market")
      .agg(
          Average_Return=("Daily_Return", "mean"),
          Risk=("Daily_Return", "std")
      )
      .reset_index()
)

plt.figure(figsize=(13,8))

plt.scatter(
    summary["Risk"],
    summary["Average_Return"],
    s=250,
    edgecolors="black"
)

# Different offsets for labels
offsets = {
    "Gold": (8,8),
    "Silver": (-45,8),
    "Crude_Oil": (8,-15),
    "Bitcoin": (8,8),
    "Ethereum": (-60,-12),
    "Nifty50": (8,-12),
    "Sensex": (-45,10),
    "SP500": (8,12)
}

for _, row in summary.iterrows():
    dx, dy = offsets.get(row["Market"], (8,8))
    plt.annotate(
        row["Market"],
        (row["Risk"], row["Average_Return"]),
        textcoords="offset points",
        xytext=(dx,dy),
        fontsize=11,
        fontweight="bold"
    )

plt.title(
    "Risk vs Return Analysis",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Risk (Standard Deviation)")
plt.ylabel("Average Daily Return (%)")

plt.grid(alpha=0.3)

plt.tight_layout()

plt.savefig("images/05_risk_return.png", dpi=300)

plt.show()