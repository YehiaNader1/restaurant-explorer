import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

PROCESSED_PATH = "data/processed/zomato_cleaned.csv"


def get_engine():
    """Build a SQLAlchemy engine from local .env credentials."""
    load_dotenv()
    connection_url = URL.create(
        drivername="mysql+pymysql",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", 3306)),
        database=os.getenv("DB_NAME"),
    )
    return create_engine(connection_url)


def load_to_mysql(csv_path: str) -> None:
    df = pd.read_csv(csv_path)
    print(f"[READ] Loaded {len(df)} cleaned rows from {csv_path}")

    engine = get_engine()

    # Clear existing rows while keeping our exact table schema and PRIMARY KEY
    with engine.begin() as conn:
        conn.execute(text("TRUNCATE TABLE restaurants;"))
        df.to_sql(
            name="restaurants",
            con=conn,
            if_exists="append",
            index=False,
            chunksize=500,
        )

    # Verify the rows actually landed in MySQL
    with engine.connect() as conn:
        row_count = conn.execute(text("SELECT COUNT(*) FROM restaurants;")).scalar()
        avg_rating = conn.execute(
            text("SELECT ROUND(AVG(aggregate_rating), 2) FROM restaurants;")
        ).scalar()

    print(f"[LOAD] Successfully loaded {row_count} rows into MySQL.")
    print(f"[VERIFY] Average rating in MySQL (excluding NULLs): {avg_rating}")


if __name__ == "__main__":
    load_to_mysql(PROCESSED_PATH)