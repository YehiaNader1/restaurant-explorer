import os
import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

st.set_page_config(page_title="Restaurant Explorer", layout="wide")


@st.cache_data
def load_data() -> pd.DataFrame:
    """Fetch cleaned restaurant records directly from MySQL."""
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

    query = """
        SELECT restaurant_id, restaurant_name, country_name, city,
               cuisines, average_cost_for_two, currency, price_range,
               aggregate_rating, rating_text, votes, latitude, longitude
        FROM restaurants
    """
    with engine.connect() as conn:
        df = pd.read_sql(text(query), conn)

    df["aggregate_rating"] = pd.to_numeric(df["aggregate_rating"], errors="coerce")
    return df


df = load_data()

st.title("Global Restaurant Explorer")
st.caption("Live data served from local MySQL (`restaurant_explorer_db.restaurants`)")

# --- Sidebar Filters ---
st.sidebar.header("Filters")

countries = ["All"] + sorted(df["country_name"].dropna().unique().tolist())
selected_country = st.sidebar.selectbox("Country", countries)

min_rating = st.sidebar.slider("Minimum Rating", 0.0, 5.0, 0.0, 0.1)

filtered_df = df.copy()
if selected_country != "All":
    filtered_df = filtered_df[filtered_df["country_name"] == selected_country]

if min_rating > 0:
    filtered_df = filtered_df[filtered_df["aggregate_rating"] >= min_rating]

# --- Top KPI Metrics ---
col1, col2, col3 = st.columns(3)
col1.metric("Restaurants Found", f"{len(filtered_df):,}")

avg_rating = filtered_df["aggregate_rating"].mean()
col2.metric("Average Rating", f"{avg_rating:.2f}" if pd.notna(avg_rating) else "N/A")
col3.metric("Total Votes", f"{int(filtered_df['votes'].sum()):,}")

# --- Bar Chart ---
st.subheader("Top 10 Cities by Restaurant Count")
top_cities = filtered_df["city"].value_counts().head(10)
st.bar_chart(top_cities)

# --- Map (drops rows with NULL coordinates) ---
st.subheader("Restaurant Map")
map_df = filtered_df[["latitude", "longitude"]].dropna()
st.caption(f"Showing {len(map_df):,} restaurants with valid GPS coordinates")
st.map(map_df)

# --- Data Table ---
st.subheader("Restaurant Records")
st.dataframe(
    filtered_df[
        ["restaurant_name", "country_name", "city", "cuisines", "aggregate_rating", "votes"]
    ],
    width="stretch",
)