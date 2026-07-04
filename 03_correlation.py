import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load master dataset
df = pd.read_csv("data/processed/master_market_data.csv")

# Convert Date
df["Date"] = pd.to_datetime(df["Date"])

# Create pivot table
pivot = df.pivot_table(
    index="Date",
    columns="Market",
    values="Close"
)

# Correlation matrix
corr = pivot.corr()

# Plot
plt.figure(figsize=(14,10))

sns.heatmap(
    corr,
    annot=True,
    cmap="RdYlGn",
    linewidths=0.5,
    fmt=".2f"
)

plt.title(
    "Correlation Between Global Financial Markets",
    fontsize=18,
    weight="bold"
)

plt.tight_layout()

plt.savefig(
    "images/03_correlation_heatmap.png",
    dpi=300
)

plt.show()