# Egg Records Cleaning with Python and Pandas

A beginner data cleaning project using a small practice dataset of weekly egg records (farm-style data).

## Problems in the raw data
- Buyer names with extra spaces and mixed capital letters
- A number written as a word ("thirty")
- A negative value and a missing value
- Dates in three different formats
- A duplicate row

## What I did
- Cleaned text with str.strip() and str.title()
- Converted columns to numbers with pd.to_numeric()
- Standardised dates with pd.to_datetime()
- Removed the duplicate with drop_duplicates()
- Checked my work: Collected minus Sold matches Left in every row
- Saved the result as clean_eggs.csv

## Results
Total collected 205, total sold 115, total left 90. Best day: 3 December 2026.

## Files
- messy_eggs.csv: the raw practice data
- clean.py: the cleaning and analysis code
- clean_eggs.csv: the cleaned data

Tools: Python, Pandas, VS Code

