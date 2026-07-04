import pandas as pd
import matplotlib.pyplot as plt

# Read Master Dataset
df = pd.read_csv("data/processed/master_market_data.csv")

# Average volatility of each market
volatility = (
    df.groupby("Market")["Volatility"]
      .mean()
      .sort_values(ascending=False)
)

# Plot
plt.figure(figsize=(14,7))

bars = plt.bar(
    volatility.index,
    volatility.values
)

# Add value labels
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height,
        f"{height:.2f}",
        ha="center",
        va="bottom",
        fontsize=9
    )

plt.title(
    "Average Daily Volatility of Global Financial Markets",
    fontsize=18,
    weight="bold"
)

plt.xlabel("Market", fontsize=12)
plt.ylabel("Average Volatility", fontsize=12)

plt.xticks(rotation=45)

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.savefig("images/02_volatility.png", dpi=300)

plt.show()