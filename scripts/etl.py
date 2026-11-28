import os
import numpy as np
import pandas as pd

RAW_PATH = "data/raw/zomato.csv"
PROCESSED_PATH = "data/processed/zomato_cleaned.csv"

COUNTRY_MAP = {
    1: "India",
    14: "Australia",
    30: "Brazil",
    37: "Canada",
    94: "Indonesia",
    148: "New Zealand",
    162: "Philippines",
    166: "Qatar",
    184: "Singapore",
    189: "South Africa",
    191: "Sri Lanka",
    208: "Turkey",
    214: "UAE",
    215: "United Kingdom",
    216: "United States",
}


def extract(path: str) -> pd.DataFrame:
    """Read the untouched raw CSV file."""
    df = pd.read_csv(path, encoding="latin-1")
    print(f"[EXTRACT] Loaded {len(df)} rows and {len(df.columns)} columns.")
    return df


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and standardize the restaurant dataset."""
    df = df.copy()

    # 1. Rename columns to lowercase snake_case (easy to query in SQL later)
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

    # 2. Drop constant column that has only "No" in all 9,551 rows
    if "switch_to_order_menu" in df.columns:
        df = df.drop(columns=["switch_to_order_menu"])

    # 3. Map numeric country_code to readable country_name
    df["country_name"] = df["country_code"].map(COUNTRY_MAP).fillna("Unknown")

    # 4. Fill missing cuisines
    df["cuisines"] = df["cuisines"].fillna("Unknown")

    # 5. Turn hidden 0 placeholders into real missing values (NaN / NULL)
    df.loc[df["aggregate_rating"] == 0, "aggregate_rating"] = np.nan
    df.loc[df["latitude"] == 0, "latitude"] = np.nan
    df.loc[df["longitude"] == 0, "longitude"] = np.nan

    df["average_cost_for_two"] = df["average_cost_for_two"].astype(float)
    df.loc[df["average_cost_for_two"] == 0, "average_cost_for_two"] = np.nan

    # 6. Convert "Yes"/"No" text flags into real True/False booleans
    bool_cols = ["has_table_booking", "has_online_delivery", "is_delivering_now"]
    for col in bool_cols:
        df[col] = df[col] == "Yes"

    print(f"[TRANSFORM] Cleaned shape: {df.shape}")
    print(f"[TRANSFORM] Average rating (excluding unrated): {df['aggregate_rating'].mean():.2f}")
    print(f"[TRANSFORM] Missing values after cleaning:")
    print(df.isna().sum()[df.isna().sum() > 0])
    return df


def load(df: pd.DataFrame, output_path: str) -> None:
    """Save cleaned data to the processed folder in standard UTF-8."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False, encoding="utf-8")
    print(f"[LOAD] Saved cleaned dataset to {output_path}")


def run_etl() -> None:
    raw_df = extract(RAW_PATH)
    clean_df = transform(raw_df)
    load(clean_df, PROCESSED_PATH)


if __name__ == "__main__":
    run_etl()