import pandas as pd

import matplotlib.pyplot as plt

df = pd.DataFrame({
    "daily_sales": [
        120, 150, 180, 200, 170,
        160, 190, 210, 175, 185,
        140, 220, 195, 165, 205,
        180, 150, 230, 175, 1500
    ]
})
mean_daily_sales=df["daily_sales"].mean()
median_daily_sales=df["daily_sales"].median()
print(f"Mean daily sales:{mean_daily_sales}")
print(f"Median daily sales:{median_daily_sales}")
plt.hist(df["daily_sales"])
plt.show()