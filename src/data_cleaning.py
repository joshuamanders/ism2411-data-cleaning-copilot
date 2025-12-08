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
def clean_product_names(df):
    """Clean product names by stripping whitespace and converting to lowercase."""
    df['product_name'] = df['product_name'].str.strip()
    df['product_name'] = df['product_name'].str.lower()
    df['product_name'] = df['product_name'].str.replace('  ', ' ') 
#cleaned the product names. did this to ensure consistency in the product names.
    return df
#filled in missing values. did this to ensure that the data is complete.
def remove_invalid_rows(df):
    """Remove rows that have all values missing or are duplicates."""
    df = df.dropna()
    df = df.drop_duplicates()
    return df
#got rid of rows that did not include any data or were duplicates. did this is to ensure that the data is clean and ready for analysis.