import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/processed/master_market_data.csv")

# Sort by Date
df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values(["Market", "Date"])

# Calculate Total Return
ranking = []

for market in df["Market"].unique():

    temp = df[df["Market"] == market]

    first_price = temp["Close"].iloc[0]
    last_price = temp["Close"].iloc[-1]

    total_return = ((last_price - first_price) / first_price) * 100

    ranking.append([market, total_return])

ranking = pd.DataFrame(
    ranking,
    columns=["Market", "Total Return"]
)

ranking = ranking.sort_values(
    by="Total Return",
    ascending=False
)

# Plot
plt.figure(figsize=(12,7))

bars = plt.barh(
    ranking["Market"],
    ranking["Total Return"]
)

plt.title(
    "Overall Market Performance Ranking",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Total Return (%)")
plt.ylabel("Market")

# Add labels
for bar in bars:
    width = bar.get_width()
    plt.text(
        width,
        bar.get_y() + bar.get_height()/2,
        f"{width:.1f}%",
        va="center",
        fontsize=9
    )

plt.tight_layout()

plt.savefig(
    "images/06_market_ranking.png",
    dpi=300
)

plt.show()