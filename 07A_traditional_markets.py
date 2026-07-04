import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/processed/master_market_data.csv")

df["Date"] = pd.to_datetime(df["Date"])

markets = [
    "Gold",
    "Crude_Oil",
    "Nifty50",
    "Sensex",
    "SP500"
]

plt.figure(figsize=(15,8))

for market in markets:

    temp = df[df["Market"] == market].copy()

    temp = temp.sort_values("Date")

    temp["Growth"] = (
        (temp["Close"] - temp["Close"].iloc[0])
        / temp["Close"].iloc[0]
    ) * 100

    plt.plot(
        temp["Date"],
        temp["Growth"],
        linewidth=2.5,
        label=market
    )

# Major Events
events = {
    "COVID Crash":"2020-03-15",
    "COVID Recovery":"2020-11-01",
    "Russia-Ukraine War":"2022-02-24",
    "Inflation Peak":"2022-06-01"
}

for name, date in events.items():

    plt.axvline(
        pd.to_datetime(date),
        linestyle="--",
        alpha=0.5,
        color="black"
    )

    plt.text(
    pd.to_datetime(date),
    plt.ylim()[1]*0.75,
    name,
    rotation=90,
    fontsize=9,
    color="black",
    bbox=dict(facecolor="white", alpha=0.7, edgecolor="none")
)
plt.title(
    "Traditional Financial Markets During Major Global Events",
    fontsize=18,
    weight="bold"
)

plt.xlabel("Year")
plt.ylabel("Growth (%)")

plt.legend()

plt.grid(alpha=0.3)

plt.tight_layout()

plt.savefig(
    "images/07A_traditional_markets.png",
    dpi=300
)

plt.show()