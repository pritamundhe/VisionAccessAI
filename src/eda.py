# src/eda.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def top_genres(df, top_n=10):
    s = df.explode('genres')
    counts = s['genres'].value_counts().nlargest(top_n)
    return counts

def plot_top_genres(counts, ax=None):
    if ax is None:
        fig, ax = plt.subplots(figsize=(8,5))
    counts.plot(kind='barh', ax=ax)
    ax.invert_yaxis()
    ax.set_title('Top Genres')
    ax.set_xlabel('Count')
    return ax

def releases_by_year(df):
    years = df['release_year'].value_counts().sort_index()
    return years

def plot_releases_by_year(years):
    fig, ax = plt.subplots(figsize=(10,4))
    years.plot(ax=ax)
    ax.set_title('Releases by Year')
    ax.set_xlabel('Year')
    ax.set_ylabel('Number of Titles')
    return ax

def top_countries(df, n=10):
    counts = df['country_primary'].value_counts().nlargest(n)
    return counts
