import pandas as pd
import numpy as np
#Read CSV File
sales_df = pd.read_csv('data/raw_sales_data.csv')

#cleans the data. uses copilot to generate functions that do the required tasks. altered the copilot to be slightly more effective.
def load_data(file_path: str):
    """Load data from a file into a pandas DataFrame."""
    return pd.read_csv(file_path)
#loaded the data. necessary to have the data loaded before cleaning it.
def clean_column_names(df):
    """Clean column names by stripping whitespace and converting to lowercase."""
    df.columns = [col.strip().lower().replace(' ', '_') for col in df.columns]
    return df
#added consistent and readable formatting to the column names. did this to make it cleaner.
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
#filled in missing values. did this to ensure that the data is complete.
def remove_invalid_rows(df):
    """Remove rows that have all values missing or are duplicates."""
    df = df.dropna
    df = df.drop_duplicates()
    return df
#got rid of rows that did not include any data or were duplicates. did this is to ensure that the data is clean and ready for analysis.