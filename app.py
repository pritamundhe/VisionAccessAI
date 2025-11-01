# app.py
import streamlit as st
import pandas as pd
from src.data_prep import load_data, clean_basic, explode_genres
from src.eda import top_genres, plot_top_genres, releases_by_year, plot_releases_by_year, top_countries
import matplotlib.pyplot as plt

st.set_page_config(layout="wide", page_title="Netflix Insights")

@st.cache_data
def load_and_prep(path='data/netflix_titles.csv'):
    df = load_data(path)
    df = clean_basic(df)
    return df

df = load_and_prep()

st.title("Netflix — Data Driven Insights")
st.sidebar.header("Filters")

# Filters
years = sorted(df['release_year'].dropna().unique())
min_year, max_year = int(min(years)), int(max(years)) if years else (1900, 2025)
year_range = st.sidebar.slider("Release year range", min_value=min_year, max_value=max_year, value=(min_year, max_year))

content_types = sorted(df['type'].dropna().unique())
ct_selected = st.sidebar.multiselect("Content type", options=content_types, default=content_types)

ratings = sorted(df['rating'].dropna().unique())
rating_selected = st.sidebar.multiselect("Rating", options=ratings, default=ratings)

# Apply filters
mask = df['release_year'].between(year_range[0], year_range[1])
mask &= df['type'].isin(ct_selected)
mask &= df['rating'].isin(rating_selected)
df_filtered = df[mask]

# Summary KPIs
col1, col2, col3 = st.columns(3)
col1.metric("Titles (filtered)", str(len(df_filtered)))
col2.metric("Unique Countries", str(df_filtered['country_primary'].nunique()))
col3.metric("Unique Genres", str(len(set(sum(df_filtered['genres'].tolist(), [])))))

# Plots
st.subheader("Top Genres")
genre_counts = top_genres(df_filtered, top_n=12)
fig1, ax1 = plt.subplots(figsize=(8,4))
genre_counts.plot(kind='barh', ax=ax1)
ax1.invert_yaxis()
st.pyplot(fig1)

st.subheader("Releases by Year")
years = releases_by_year(df_filtered)
fig2, ax2 = plt.subplots(figsize=(10,3))
years.plot(ax=ax2)
st.pyplot(fig2)

st.subheader("Top Countries")
country_counts = top_countries(df_filtered, n=10)
fig3, ax3 = plt.subplots(figsize=(8,4))
country_counts.plot(kind='bar', ax=ax3)
st.pyplot(fig3)

# Show raw table if user wants
with st.expander("Show filtered table"):
    st.dataframe(df_filtered[['title','type','release_year','country_primary','rating','duration']].head(200))
