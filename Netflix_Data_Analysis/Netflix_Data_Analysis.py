# ===============================================================
# Project : Netflix Data Analysis Dashboard
# Author : Rohit Navin Dhumal
# ===============================================================

import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Netflix Data Analysis Dashboard",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Netflix Data Analysis Dashboard")
st.caption("By Rohit Navin Dhumal")

# ---------------------------------------------------------------
# TASK 1 - NETFLIX DATA CLEANING & PREPARATION
# ---------------------------------------------------------------

@st.cache_data
def load_dataset(uploaded_file):
    data = pd.read_csv(uploaded_file)
    return data


def clean_dataset(data):
    cleaned = data.copy()

    text_columns = [
        "show_id", "type", "title", "director", "country",
        "rating", "duration", "listed_in"
    ]

    cleaned[text_columns] = cleaned[text_columns].astype("string")

    cleaned[text_columns] = cleaned[text_columns].apply(
        lambda column: column.str.strip()
    )

    cleaned["country"] = cleaned["country"].replace(
        ["Not Given", "nan", ""], pd.NA
    )

    cleaned["country"] = cleaned["country"].fillna("Not Available")
    cleaned["director"] = cleaned["director"].fillna("Not Available")
    cleaned["rating"] = cleaned["rating"].fillna("Not Available")
    cleaned["duration"] = cleaned["duration"].fillna("Not Available")
    cleaned["listed_in"] = cleaned["listed_in"].fillna("Not Available")

    cleaned["type"] = cleaned["type"].str.title()
    cleaned["rating"] = cleaned["rating"].str.upper()
    cleaned["country"] = cleaned["country"].str.replace(
        r"\s*,\s*", ", ", regex=True
    )

    cleaned["date_added"] = pd.to_datetime(
        cleaned["date_added"], errors="coerce"
    )

    cleaned["release_year"] = pd.to_numeric(
        cleaned["release_year"], errors="coerce"
    )

    cleaned = cleaned.drop_duplicates().reset_index(drop=True)

    return cleaned


uploaded_file = st.sidebar.file_uploader(
    "Upload Netflix Dataset CSV",
    type=["csv"]
)

data_source = uploaded_file or Path("Dataset.csv")
df_raw = load_dataset(data_source)
df = clean_dataset(df_raw)

st.sidebar.success("Dataset loaded and cleaned")

st.header("Task 1: Netflix Data Cleaning & Preparation")

metric1, metric2, metric3 = st.columns(3)
metric1.metric("Total Records", f"{len(df):,}")
metric2.metric("Total Columns", len(df.columns))
metric3.metric("Duplicate Records After Cleaning", int(df.duplicated().sum()))

with st.expander("View dataset preview and data information"):
    st.subheader("First Five Records")
    st.dataframe(df.head())
    st.subheader("Dataset Information")
    st.write(pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str).values,
        "Missing Values": df.isna().sum().values
    }))
    st.subheader("Missing Values")
    st.dataframe(df.isna().sum().rename("Missing Count"))

st.download_button(
    "Download Cleaned Netflix Dataset",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="Netflix_Cleaned_Dataset.csv",
    mime="text/csv"
)

# ---------------------------------------------------------------
# TASK 2 - CONTENT TYPE ANALYSIS DASHBOARD
# ---------------------------------------------------------------

st.header("Task 2: Content Type Analysis Dashboard")

type_count = df["type"].value_counts().rename_axis("Content Type").reset_index(name="Total")
type_count["Percentage"] = (
    type_count["Total"] / type_count["Total"].sum() * 100
).round(2)

movie_total = df["type"].eq("Movie").sum()
tv_total = df["type"].eq("TV Show").sum()

col1, col2 = st.columns(2)
col1.metric("Movies", f"{movie_total:,}")
col2.metric("TV Shows", f"{tv_total:,}")

type_col1, type_col2 = st.columns(2)

with type_col1:
    st.subheader("Movies vs TV Shows")
    fig_type = px.bar(
        type_count,
        x="Content Type",
        y="Total",
        color="Content Type",
        text="Total",
        title="Netflix Content Type Distribution"
    )
    st.plotly_chart(fig_type, use_container_width=True)

with type_col2:
    st.subheader("Content Proportion")
    fig_type_pie = px.pie(
        type_count,
        names="Content Type",
        values="Total",
        hole=0.4,
        title="Movies and TV Shows Percentage"
    )
    st.plotly_chart(fig_type_pie, use_container_width=True)

st.dataframe(type_count, use_container_width=True)

# ---------------------------------------------------------------
# TASK 3 - COUNTRY-WISE NETFLIX CONTENT ANALYSIS
# ---------------------------------------------------------------

st.header("Task 3: Country-Wise Netflix Content Analysis")

country_data = (
    df.assign(country=df["country"].str.split(", "))
      .explode("country")
      .assign(country=lambda table: table["country"].str.strip())
      .query("country != 'Not Available'")
)

country_count = (
    country_data.groupby("country")["show_id"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
    .reset_index(name="Content Count")
)

country_col1, country_col2 = st.columns(2)

with country_col1:
    st.subheader("Top 10 Content-Producing Countries")
    fig_country = px.bar(
        country_count.sort_values("Content Count"),
        x="Content Count",
        y="country",
        orientation="h",
        text="Content Count",
        title="Top 10 Countries"
    )
    st.plotly_chart(fig_country, use_container_width=True)

with country_col2:
    st.subheader("Country Ranking")
    st.dataframe(country_count, use_container_width=True)

# ---------------------------------------------------------------
# TASK 4 - TREND ANALYSIS BY RELEASE YEAR
# ---------------------------------------------------------------

st.header("Task 4: Trend Analysis by Release Year")

year_count = (
    df.groupby("release_year")["show_id"]
    .nunique()
    .reset_index(name="Content Releases")
    .sort_values("release_year")
)

fig_year = px.line(
    year_count,
    x="release_year",
    y="Content Releases",
    markers=True,
    title="Netflix Content Releases by Release Year"
)
st.plotly_chart(fig_year, use_container_width=True)

year_type = (
    df.groupby(["release_year", "type"])["show_id"]
    .nunique()
    .reset_index(name="Content Count")
)

fig_year_type = px.line(
    year_type,
    x="release_year",
    y="Content Count",
    color="type",
    markers=True,
    title="Yearly Releases by Content Type"
)
st.plotly_chart(fig_year_type, use_container_width=True)

# ---------------------------------------------------------------
# TASK 5 - CONTENT RATING & GENRE ANALYSIS
# ---------------------------------------------------------------

st.header("Task 5: Content Rating & Genre Analysis")

rating_count = (
    df.query("rating != 'Not Available'")
    .groupby("rating")["show_id"]
    .nunique()
    .sort_values(ascending=False)
    .reset_index(name="Content Count")
)

genre_data = (
    df.assign(genre=df["listed_in"].str.split(", "))
      .explode("genre")
      .assign(genre=lambda table: table["genre"].str.strip())
      .query("genre != 'Not Available'")
)

genre_count = (
    genre_data.groupby("genre")["show_id"]
    .nunique()
    .sort_values(ascending=False)
    .head(15)
    .reset_index(name="Content Count")
)

rating_col1, rating_col2 = st.columns(2)

with rating_col1:
    st.subheader("Content Rating Distribution")
    fig_rating = px.bar(
        rating_count,
        x="rating",
        y="Content Count",
        color="rating",
        title="Netflix Content by Rating"
    )
    st.plotly_chart(fig_rating, use_container_width=True)

with rating_col2:
    st.subheader("Top 15 Genres")
    fig_genre = px.bar(
        genre_count.sort_values("Content Count"),
        x="Content Count",
        y="genre",
        orientation="h",
        title="Most Common Netflix Genres"
    )
    st.plotly_chart(fig_genre, use_container_width=True)

rating_type = pd.crosstab(df["rating"], df["type"])
st.subheader("Rating Comparison Across Content Types")
st.dataframe(rating_type, use_container_width=True)

fig_rating_type = px.imshow(
    rating_type,
    text_auto=True,
    aspect="auto",
    title="Content Rating by Type"
)
st.plotly_chart(fig_rating_type, use_container_width=True)

# ---------------------------------------------------------------
# TASK 6 - NETFLIX BUSINESS INSIGHTS REPORT
# ---------------------------------------------------------------

st.header("Task 6: Netflix Business Insights Report")

total_titles = df["show_id"].nunique()
movie_percentage = round(movie_total / total_titles * 100, 2)
tv_percentage = round(tv_total / total_titles * 100, 2)
top_country = country_count.iloc[0]["country"]
top_country_total = int(country_count.iloc[0]["Content Count"])
top_genre = genre_count.iloc[0]["genre"]
top_genre_total = int(genre_count.iloc[0]["Content Count"])
top_rating = rating_count.iloc[0]["rating"]
top_rating_total = int(rating_count.iloc[0]["Content Count"])
peak_year = int(
    year_count.loc[year_count["Content Releases"].idxmax(), "release_year"]
)
peak_year_total = int(year_count["Content Releases"].max())

business1, business2, business3, business4 = st.columns(4)
business1.metric("Total Titles", f"{total_titles:,}")
business2.metric("Movie Share", f"{movie_percentage}%")
business3.metric("TV Show Share", f"{tv_percentage}%")
business4.metric("Peak Release Year", peak_year)

st.subheader("Key Business Insights")

insights = pd.DataFrame({
    "Business Finding": [
        f"Movies account for {movie_percentage}% of the titles in this dataset.",
        f"TV Shows account for {tv_percentage}% of the titles in this dataset.",
        f"{top_country} is the leading country by title count ({top_country_total}).",
        f"{top_genre} is the most common listed genre ({top_genre_total}).",
        f"{top_rating} is the most frequent content rating ({top_rating_total}).",
        f"{peak_year} has the highest number of releases in the dataset ({peak_year_total})."
    ]
})

st.dataframe(insights, use_container_width=True)

st.subheader("Business Report Summary")
report_text = f"""
NETFLIX BUSINESS INSIGHTS REPORT

Total titles analysed: {total_titles}

Content type:
Movies: {movie_total} ({movie_percentage}%)
TV Shows: {tv_total} ({tv_percentage}%)

Leading country: {top_country} ({top_country_total} titles)
Most common genre: {top_genre} ({top_genre_total} titles)
Most common rating: {top_rating} ({top_rating_total} titles)
Peak release year: {peak_year} ({peak_year_total} titles)

Note:
Country counts may include the same title under multiple countries because
some Netflix titles are associated with more than one country.
Genre counts may include the same title under multiple genres.
Release year represents the title's release year, not necessarily the date
it was added to Netflix.
"""

st.text_area("Generated Business Report", report_text, height=260)

st.download_button(
    "Download Business Insights Report",
    data=report_text,
    file_name="Netflix_Business_Insights_Report.txt",
    mime="text/plain"
)

# ---------------------------------------------------------------
# FOOTER
# ---------------------------------------------------------------

st.divider()
st.caption("Netflix Data Analysis Dashboard | Python, Pandas, Streamlit, Plotly and Seaborn")
st.caption("Developed by Rohit Navin Dhumal")
