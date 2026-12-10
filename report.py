"""Assignment 3 - Qahwa Corner sales report (do not change this file)."""
import os
import pandas as pd

df = pd.read_csv("cafe_sales.csv")
branch = os.environ.get("BRANCH", "All")
if branch != "All":
    df = df[df["branch"] == branch]

print(f"Branch: {branch}")
print(f"Orders: {len(df)}")
print(f"Revenue: SAR {df['total_sar'].sum():,}")
print("Revenue by category:")
print(df.groupby("category")["total_sar"].sum().sort_values(ascending=False).to_string())
