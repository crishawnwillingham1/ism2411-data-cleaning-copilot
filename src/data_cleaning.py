"""
Data cleaning pipeline for messy sales data.

This script loads the raw sales CSV, applies basic cleaning steps
(column name standardization, trimming whitespace, converting values to numeric,
handling missing values, removing invalid rows), and saves a cleaned version
to data/processed.
"""

import pandas as pd


# Load the raw sales data into a pandas DataFrame.
def load_data(file_path: str) -> pd.DataFrame:
    """Read the CSV file from the given path and return a DataFrame."""
    return pd.read_csv(file_path)


# Standardize column names by stripping whitespace, lowercasing,
# and replacing spaces with underscores.
def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = (
        df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
    )
    return df


# Remove extra whitespace from all text columns.
def strip_text_whitespace(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()
    return df


# Convert price and qty to numeric values (coerce errors → NaN).
def convert_numeric(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["qty"] = pd.to_numeric(df["qty"], errors="coerce")
    return df


# Handle missing values by removing rows missing price or qty.
def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df = df.dropna(subset=["price", "qty"])
    return df


# Remove rows with invalid negative values.
def remove_invalid_rows(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df = df[(df["price"] >= 0) & (df["qty"] >= 0)]
    return df


if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = strip_text_whitespace(df_clean)
    df_clean = convert_numeric(df_clean)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)

    df_clean.to_csv(cleaned_path, index=False)
    print("Cleaning complete. First few rows:")
    print(df_clean.head())
