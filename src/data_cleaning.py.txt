import pandas as pd
import numpy as np 

#Read CSV file
sales_df = pd.read_csv('data/raw/sales_data_raw.csv')

import pandas as pd
import pandas as pd

def load_data(file_path: str):
    """Load data from a file into a pandas DataFrame."""
    return pd.read_csv(file_path)

def clean_column_names(df):
    """Clean column names by stripping whitespace and converting to lowercase."""
    df.columns = [col.strip().lower().replace(' ', '_') for col in df.columns]
    return df

def handle_missing_values(df):
    """Handle missing values by filling numeric columns with their mean and categorical columns with their mode."""
    for column in df.columns:
        if df[column].dtype == 'object':
            mode_val = df[column].mode().iloc[0] if not df[column].mode().empty else ''
            df[column].fillna(mode_val, inplace=True)
        else:
            mean_val = df[column].mean()
            df[column].fillna(mean_val, inplace=True)
    return df

def remove_invalid_rows(df):
    """Remove rows that have all values missing or are duplicates."""
    df = df.dropna(how='all')
    df = df.drop_duplicates()
    return df