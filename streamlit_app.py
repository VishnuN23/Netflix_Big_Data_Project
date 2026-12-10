import streamlit as st
import pandas as pd
from snowflake.snowpark.context import get_active_session

st.set_page_config(page_title="Netflix Dashboard", layout="wide")

session = get_active_session()

df = session.table("NETFLIX_DB1.PUBLIC.NETFLIX_TITLES_CLEANED").to_pandas()

st.title("Netflix Movies and TV Shows Dashboard")
st.write("Explore Netflix content by type, country and release year.")

countries = sorted({
    country.strip()
    for value in df["COUNTRY"].dropna()
    for country in str(value).split(",")
    if country.strip() and country.strip() != "Unknown"
})

selected_country = st.selectbox("Select a Country", ["All Countries"] + countries)

if selected_country != "All Countries":
    df = df[df["COUNTRY"].str.contains(selected_country, case=False, na=False)]

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Titles", len(df))

with col2:
    st.metric("Movies", int((df["TYPE"] == "Movie").sum()))

st.subheader("Movies vs TV Shows")

type_counts = df["TYPE"].value_counts()
st.bar_chart(type_counts)

st.subheader("Titles by Release Year")

df["RELEASE_YEAR"] = pd.to_numeric(df["RELEASE_YEAR"], errors="coerce")

year_counts = (
    df.groupby("RELEASE_YEAR")
    .size()
    .sort_index()
)

st.line_chart(year_counts)

st.subheader("Top 10 Countries")

country_counts = (
    df[df["COUNTRY"] != "Unknown"]["COUNTRY"]
    .value_counts()
    .head(10)
)

st.bar_chart(country_counts)

st.subheader("Netflix Dataset Preview")
st.dataframe(df.head(20))