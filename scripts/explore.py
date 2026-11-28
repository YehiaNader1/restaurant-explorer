import pandas as pd

df = pd.read_csv("data/raw/zomato.csv", encoding="latin-1")

print("=== SHAPE (rows, columns) ===")
print(df.shape)

print("\n=== COLUMNS & DATA TYPES ===")
print(df.dtypes)

print("\n=== MISSING VALUES PER COLUMN ===")
print(df.isna().sum())

print("\n=== DUPLICATE ROWS ===")
print(df.duplicated().sum())

print("\n=== FIRST 3 ROWS (TRANSPOSED) ===")
print(df.head(3).T)

print("\n=== HIDDEN DATA CHECKS ===")
print("Unique Restaurant IDs:", df["Restaurant ID"].nunique())
print("Rows with 0 Latitude or Longitude:", ((df["Latitude"] == 0) | (df["Longitude"] == 0)).sum())
print("Rows with 0 Aggregate rating:", (df["Aggregate rating"] == 0).sum())
print("Rows with 0 Average Cost for two:", (df["Average Cost for two"] == 0).sum())

print("\n=== RATING TEXT COUNTS ===")
print(df["Rating text"].value_counts())

print("\n=== SWITCH TO ORDER MENU VALUES ===")
print(df["Switch to order menu"].value_counts())

print("\n=== COUNTRY CODE & CURRENCY PAIRS ===")
print(df[["Country Code", "Currency"]].drop_duplicates().sort_values("Country Code").to_string(index=False))