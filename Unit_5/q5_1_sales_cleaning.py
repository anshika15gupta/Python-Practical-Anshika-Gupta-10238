# Name: Anshika Gupta | Roll No: RU-25-10238 | Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation (Pandas)
import pandas as pd
import numpy as np

data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015, 1003, 1010],
    "Date": pd.to_datetime(["2026-01-05", "2026-01-07", "2026-01-10", "2026-01-12", "2026-01-15", "2026-01-18",
                            "2026-01-20", "2026-01-22", "2026-01-25", "2026-01-28", "2026-02-01", "2026-02-03",
                            "2026-02-05", "2026-02-08", "2026-02-10", "2026-01-10", "2026-01-28"]),
    "Region": ["North", "South", "East", "West", "North", np.nan, "East", "West", "South", "North", "East", "West", "South", "North", "East", "East", "North"],
    "Category": ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery", "Electronics", "Clothing", np.nan, "Electronics", "Grocery", "Clothing", "Electronics", "Grocery", "Clothing", "Grocery", "Electronics"],
    "Product": ["Phone", "Shirt", "Rice", "Laptop", "Jeans", "Oil", "Tablet", "Jacket", "Salt", "Camera", "Tea", "Saree", "TV", "Sugar", "Kurta", "Rice", "Camera"],
    "Units_Sold": [5, 10, 50, 3, 8, np.nan, 4, 6, 100, 2, 40, 7, np.nan, 60, 9, 50, 2],
    "Unit_Price": [15000, 800, 60, 55000, 1500, 150, 20000, 3000, 20, 30000, 250, 2500, 45000, np.nan, 700, 60, 30000],
}
df = pd.DataFrame(data)
print("Raw shape:", df.shape, "| Missing values:\n", df.isna().sum(), sep="\n")

df = df.drop_duplicates()
print("\nAfter removing duplicates:", df.shape)

for col in ("Units_Sold", "Unit_Price"):
    df[col] = df[col].fillna(df[col].median())
for col in ("Region", "Category"):
    df[col] = df[col].fillna(df[col].mode()[0])

df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]       # Series arithmetic
df = df.reset_index(drop=True)

print("\nloc  - High-value orders (> 50000):")
print(df.loc[df["Total_Sales"] > 50000, ["Order_ID", "Product", "Total_Sales"]])
print("\niloc - First 3 rows, first 4 columns:")
print(df.iloc[:3, :4])

print("\nSummary by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nSummary by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\ndescribe():")
print(df.describe())
df.to_csv("cleaned_sales.csv", index=False)
