
import pandas as pd
import numpy as np

np.random.seed(42)

months = pd.date_range(
    start="2024-01-01",
    periods=24,
    freq="MS"
)

block_base = {
    "A": 1800,
    "B": 2066,
    "C": 2333,
    "D": 2600
}

data = []

for month in months:
    for block, base in block_base.items():

        seasonal = 300 if month.month in [4, 5, 6] else 0

        noise = np.random.normal(0, 80)

        units = int(base + seasonal + noise)
        units = max(units, 0)

        bill = units * 7.5

        data.append({
            "month": month,
            "block": block,
            "units_kwh": units,
            "bill_inr": bill
        })

df = pd.DataFrame(data)

df.to_csv("society_power.csv", index=False)

print("Dataset created successfully!")
print(df.head())
print("Dataset shape:", df.shape)
