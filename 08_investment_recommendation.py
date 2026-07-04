import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/processed/master_market_data.csv")

# Calculate Return
df["Daily_Return"] = df.groupby("Market")["Close"].pct_change() * 100

summary = (
    df.groupby("Market")
    .agg(
        Average_Return=("Daily_Return", "mean"),
        Risk=("Daily_Return", "std")
    )
    .reset_index()
)

# Score = Return / Risk
summary["Investment Score"] = (
    summary["Average_Return"] / summary["Risk"]
)

summary = summary.sort_values(
    "Investment Score",
    ascending=False
)

plt.figure(figsize=(12,7))

bars = plt.barh(
    summary["Market"],
    summary["Investment Score"]
)

plt.title(
    "Investment Recommendation Ranking",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Investment Score (Higher is Better)")
plt.ylabel("Market")

for bar in bars:
    width = bar.get_width()
    plt.text(
        width,
        bar.get_y()+bar.get_height()/2,
        f"{width:.2f}",
        va="center"
    )

plt.tight_layout()

plt.savefig(
    "images/08_investment_recommendation.png",
    dpi=300
)

plt.show()

print(summary)