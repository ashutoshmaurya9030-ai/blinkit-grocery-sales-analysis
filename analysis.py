from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "data" / "BlinkIT_Grocery_Data_Original.xlsx"
df = pd.read_excel(SOURCE)
clean = df.copy()
fat = clean["Item Fat Content"].astype(str).str.strip().str.lower()
clean["Item Fat Content"] = fat.map({"lf":"Low Fat", "low fat":"Low Fat", "reg":"Regular", "regular":"Regular"}).fillna(clean["Item Fat Content"])
item_median = clean.groupby("Item Identifier")["Item Weight"].transform("median")
type_median = clean.groupby("Item Type")["Item Weight"].transform("median")
clean["Item Weight"] = clean["Item Weight"].fillna(item_median).fillna(type_median)
clean["Weight Imputation Flag"] = df["Item Weight"].isna().astype(int)
clean["Fat Label Standardized Flag"] = (df["Item Fat Content"].astype(str).str.strip() != clean["Item Fat Content"].astype(str)).astype(int)
clean["Outlet Age at 2022"] = 2022 - clean["Outlet Establishment Year"]
clean["Sales per Record"] = clean["Sales"]
clean.to_excel(ROOT / "data" / "BlinkIT_Grocery_Data_Cleaned.xlsx", index=False)
print(f"Rows: {len(df):,}; source columns: {len(df.columns)}")
print(f"Total sales: {df['Sales'].sum():,.1f} dataset units")
print(f"Average rating: {df['Rating'].mean():.2f} / 5")
print(f"Exact duplicate rows: {df.duplicated().sum():,}")
print("Missing values:\n" + df.isna().sum().to_string())
print("Sales by item type:\n" + df.groupby("Item Type")["Sales"].sum().sort_values(ascending=False).to_string())
print("Sales by outlet:\n" + df.groupby("Outlet Identifier")["Sales"].sum().sort_values(ascending=False).to_string())
print("Outlet size labels with multiple values:\n" + df.groupby("Outlet Identifier")["Outlet Size"].nunique().loc[lambda x: x > 1].to_string())
