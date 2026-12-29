
import pandas as pd
from pathlib import Path

# Load scraped dataset
file_path = Path("data/scraped_data.csv")
df = pd.read_csv(file_path)

print("BEFORE CLEANING")
print("Total records:", len(df))
print("Missing values:\n", df.isnull().sum())
print("Duplicate records:", df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Remove records with missing essential information
df = df.dropna(subset=["Title", "Price", "Rating", "Product URL"])

# Remove extra spaces from text columns
for column in ["Title", "Availability", "Rating"]:
    df[column] = df[column].astype(str).str.strip()

# Convert price into numeric values
df["Price"] = (
    df["Price"]
    .astype(str)
    .str.replace("£", "", regex=False)
    .str.replace("Â", "", regex=False)
    .str.strip()
)

df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# Remove records with invalid prices
df = df.dropna(subset=["Price"])

# Save cleaned dataset
output_path = Path("data/cleaned_data.csv")
df.to_csv(output_path, index=False)

print("\nAFTER CLEANING")
print("Total records:", len(df))
print("Missing values:\n", df.isnull().sum())
print("Duplicate records:", df.duplicated().sum())
print("\nCleaned dataset saved:", output_path)
