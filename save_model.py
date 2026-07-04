import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier

# Load Dataset
df = pd.read_csv("data/processed/master_market_data.csv")

df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values(["Market", "Date"])

# --------------------------
# Feature Engineering
# --------------------------

df["Daily_Return"] = df.groupby("Market")["Close"].pct_change()

df["Prev_Return"] = df.groupby("Market")["Daily_Return"].shift(1)

df["MA5"] = (
    df.groupby("Market")["Close"]
    .rolling(5)
    .mean()
    .reset_index(level=0, drop=True)
)

df["MA10"] = (
    df.groupby("Market")["Close"]
    .rolling(10)
    .mean()
    .reset_index(level=0, drop=True)
)

df["MA20"] = (
    df.groupby("Market")["Close"]
    .rolling(20)
    .mean()
    .reset_index(level=0, drop=True)
)

df["Volatility"] = (
    df.groupby("Market")["Daily_Return"]
    .rolling(5)
    .std()
    .reset_index(level=0, drop=True)
)

df["Target"] = (
    df.groupby("Market")["Close"].shift(-1) > df["Close"]
).astype(int)

df = df.dropna()

X = df[
    [
        "Prev_Return",
        "Daily_Return",
        "MA5",
        "MA10",
        "MA20",
        "Volatility",
        "Volume"
    ]
]

y = df["Target"]

# Train Model
model = RandomForestClassifier(
    n_estimators=300,
    max_depth=12,
    min_samples_split=5,
    random_state=42
)

model.fit(X, y)

# Save Model
joblib.dump(model, "models/market_model.pkl")

print("="*50)
print("MODEL SAVED SUCCESSFULLY")
print("="*50)
print("Location : models/market_model.pkl")