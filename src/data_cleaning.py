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
    df['prodname'] = df['prodname'].str.strip()
    df['prodname'] = df['prodname'].str.lower()
    df['prodname'] = df['prodname'].str.replace('  ', ' ') 
    return df
#cleaned the product names. did this to ensure consistency in the product names.
def clean_product_names(df):
    """Clean product names by stripping whitespace and converting to lowercase."""
    df['category'] = df['category'].str.strip()
    df['category'] = df['category'].str.lower()
    df['category'] = df['category'].str.replace('  ', ' ') 
    df['category'] = df['category'].str.replace('"', ' ') 
    return df
#cleaned the category names. did this for cleanness.
def clean_prices_and_quantities(df):
    """Clean price and quantity columns by removing non-numeric characters and converting to numeric types."""
    df[['price', 'qty']] = df [['price', 'qty']].apply(pd.to_numeric, errors='coerce')
    df['price'] = df['price'].mask(df['price'] <= 0)
    df['qty'] = df['qty'].mask(df['qty'] < 0)
    return df
#cleaned prices and quantities formatting. made them more readable and intuitive
def remove_invalid_rows(df):
    """Remove rows that have all values missing or are duplicates."""
    df = df.dropna()
    df = df.drop_duplicates()
    return df
#got rid of rows that did not include any data or were duplicates. did this is to ensure that the data is clean and ready for analysis.

if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)
    df_clean.to_csv(cleaned_path, index=False)
    print("Cleaning complete. First few rows:")
    print(df_clean.head())