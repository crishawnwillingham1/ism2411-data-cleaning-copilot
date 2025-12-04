ism2411-data-cleaning-copilot

This project cleans a messy sales dataset using Python and pandas. It demonstrates a simple, reusable data-cleaning workflow that loads the raw CSV, cleans it, and saves a processed version.

Project Structure

data/raw/sales_data_raw.csv

data/processed/sales_data_clean.csv

src/data_cleaning.py

README.md

reflection.md

Requirements

You must have Python 3 installed.
You must also install the pandas library using:

pip3 install pandas

How to Run the Script

Navigate to the project folder in your terminal, then run:

python3 src/data_cleaning.py

What the Script Does

Loads the raw sales CSV file.

Cleans and standardizes column names.

Strips whitespace from text columns.

Converts “price” and “qty” to numeric values.

Handles missing data by removing rows missing required values.

Removes invalid rows with negative or impossible values.

Saves the cleaned dataset to:
data/processed/sales_data_clean.csv

Prints the first few rows of the cleaned dataset.