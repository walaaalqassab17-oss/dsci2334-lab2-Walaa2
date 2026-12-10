cat << 'EOF' > report.py
import os
import pandas as pd

df = pd.read_csv("cafe_sales.csv")
branch = os.environ.get("BRANCH")
if branch:
    df = df[df["branch"] == branch]

print(f"Orders: {len(df)}")
print(f"Total revenue: {df['total_sar'].sum()}")
print("\nRevenue by category:")
print(df.groupby("category")["total_sar"].sum().to_string())
EOF
