import pandas as pd
import numpy as np


data = {
    "Date": pd.date_range(start="2024-01-01", periods=10),
    "Open": [100, 102, 101, 105, 107, 106, 108, 110, 109, 111],
    "Close": [102, 101, 105, 107, 106, 108, 110, 109, 111, 115],
    "High": [103, 103, 106, 108, 108, 109, 111, 111, 112, 116],
    "Low": [99, 100, 100, 104, 105, 105, 107, 108, 108, 110],
    "Volume": [1000, 1200, 1500, 1300, 1600, 1700, 2000, 1800, 2200, 2500]
}

df = pd.DataFrame(data)

print("Original DataFrame:\n")
print(df)

# -------------------------------
# Task 1 – Daily Price Change
# -------------------------------
df["Change"] = df["Close"] - df["Open"]

# -------------------------------
# Task 2 – Percentage Change
# -------------------------------
df["Pct_Change"] = (df["Change"] / df["Open"]) * 100

# -------------------------------
# Task 3 – Days Stock Increased
# -------------------------------
increased_days = df[df["Close"] > df["Open"]]
print("\nDays Stock Increased:\n")
print(increased_days)

# -------------------------------
# Task 4 – Highest Closing Price
# -------------------------------
max_close = df["Close"].max()
max_close_date = df.loc[df["Close"].idxmax(), "Date"]

print("\nHighest Closing Price:", max_close)
print("Date of Highest Close:", max_close_date)

# -------------------------------
# Task 5 – High Volume Days
# -------------------------------
high_volume = df[df["Volume"] > 1800]
print("\nHigh Volume Days:\n")
print(high_volume)

# -------------------------------
# Task 6 – Sort by Percentage Change
# -------------------------------
sorted_df = df.sort_values("Pct_Change", ascending=False)
print("\nSorted by Percentage Change:\n")
print(sorted_df)

# -------------------------------
# Task 7 – Basic Statistics
# -------------------------------
print("\nBasic Statistics:")
print("Average Close Price:", df["Close"].mean())
print("Maximum Volume:", df["Volume"].max())
print("Minimum Low Price:", df["Low"].min())

# -------------------------------
# Bonus – Trend Column
# -------------------------------

df["Trend"] = np.where(df["Close"] > df["Open"], "Bullish", "Bearish")


print("\nFinal DataFrame with Analysis:\n")
print(df)
