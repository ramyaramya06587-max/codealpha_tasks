
import pandas as pd
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("data/cleaned_data.csv")

# Generate quality report
report = []

report.append("CODEALPHA - WEB SCRAPING DATA QUALITY REPORT")
report.append("=" * 50)

report.append(f"Total records: {len(df)}")
report.append(f"Total columns: {len(df.columns)}")
report.append(f"Missing values: {df.isnull().sum().sum()}")
report.append(f"Duplicate records: {df.duplicated().sum()}")

report.append("\nPRICE ANALYSIS")
report.append("-" * 30)
report.append(f"Minimum price: £{df['Price'].min():.2f}")
report.append(f"Maximum price: £{df['Price'].max():.2f}")
report.append(f"Average price: £{df['Price'].mean():.2f}")
report.append(f"Median price: £{df['Price'].median():.2f}")

report.append("\nRATING DISTRIBUTION")
report.append("-" * 30)

rating_counts = df["Rating"].value_counts()

for rating, count in rating_counts.items():
    report.append(f"{rating}: {count} books")

report.append("\nAVAILABILITY")
report.append("-" * 30)

availability_counts = df["Availability"].value_counts()

for status, count in availability_counts.items():
    report.append(f"{status}: {count} books")

report.append("\nDATA QUALITY CHECK")
report.append("-" * 30)

for column in df.columns:
    report.append(
        f"{column}: {df[column].isnull().sum()} missing values"
    )

# Save report
output_path = Path("data/data_quality_report.txt")
output_path.write_text("\n".join(report), encoding="utf-8")

print("\n".join(report))
print("\nReport saved successfully!")
