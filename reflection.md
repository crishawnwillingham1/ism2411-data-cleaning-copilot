# Reflection

This assignment helped me understand how to build a simple and reusable data-cleaning pipeline using Python and pandas. I learned how to load a raw CSV file inspect the structure and apply a series of cleaning functions to prepare the dataset for analysis.

One key part of the workflow was standardizing the column names. The raw file had inconsistent spacing and capitalization. So I wrote a function that strips whitespace, lowercases all names, and replaces spaces with underscores. This makes the dataset much easier to work with later.

I also learned how to clean text data by removing extra whitespace from string columns. Which helped prevent mismatches when filtering or grouping data. Another important step was handling missing values. For this dataset, rows missing a price or quantity could not be used, so I removed those rows.

The assignment also required converting the `price` and `qty` columns to numeric types, since they were read in as strings. After converting them I was able to remove invalid rows with negative values.

Finally, the cleaned dataset was saved to the `data/processed` folder and the script prints the first few rows so I can confirm everything looks correct. Overall, this assignment helped me practice writing modular cleaning functions and organizing a reproducible workflow.
