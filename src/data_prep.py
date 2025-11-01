# src/data_prep.py
import pandas as pd
from dateutil import parser
import numpy as np

def load_data(path):
    df = pd.read_csv(path)
    return df

def clean_basic(df):
    # Standardize column names
    df.columns = [c.strip().lower() for c in df.columns]
    
    # Parse dates
    if 'date_added' in df.columns:
        df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
    
    # Split genres (listed_in) into list
    if 'listed_in' in df.columns:
        df['genres'] = df['listed_in'].fillna('').apply(lambda s: [g.strip() for g in s.split(',')] if s else [])
    
    # Normalize country column to first country shown
    if 'country' in df.columns:
        df['country_primary'] = df['country'].fillna('').apply(lambda s: s.split(',')[0].strip() if s else 'Unknown')
    
    # Cast -> list of actors
    if 'cast' in df.columns:
        df['cast_list'] = df['cast'].fillna('').apply(lambda s: [p.strip() for p in s.split(',')] if s else [])
    
    # Duration: numeric minutes or seasons
    if 'duration' in df.columns:
        def parse_duration(x):
            if pd.isna(x): return np.nan
            if 'min' in str(x):
                return int(str(x).replace('min','').strip())
            if 'Season' in str(x) or 'Seasons' in str(x):
                try:
                    return int(str(x).split()[0])
                except:
                    return np.nan
            return np.nan
        df['duration_parsed'] = df['duration'].apply(parse_duration)
    
    # Release year numeric
    if 'release_year' in df.columns:
        df['release_year'] = pd.to_numeric(df['release_year'], errors='coerce').astype('Int64')
    
    return df

def explode_genres(df):
    # long format for genre analysis
    s = df.explode('genres')
    s['genres'] = s['genres'].replace('', np.nan)
    return s
