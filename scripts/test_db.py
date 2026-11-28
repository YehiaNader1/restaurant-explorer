import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

load_dotenv()

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", 3306)),
    database=os.getenv("DB_NAME"),
)

engine = create_engine(connection_url)

with engine.connect() as conn:
    db_name = conn.execute(text("SELECT DATABASE();")).scalar()
    tables = conn.execute(text("SHOW TABLES;")).fetchall()
    print(f"Connected successfully to database: {db_name}")
    print(f"Tables found: {[row[0] for row in tables]}")