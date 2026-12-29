
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# =====================================
# 1. LOAD NETFLIX DATASET
# =====================================

df = pd.read_csv("netflix_titles.csv")

print("FIRST 5 RECORDS:")
print(df.head())

print("\nDATASET INFORMATION:")
df.info()

print("\nDATASET SHAPE:")
print(df.shape)


# =====================================
# 2. DATA QUALITY ANALYSIS
# =====================================

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())


# =====================================
# 3. CONTENT TYPE ANALYSIS
# =====================================

print("\nCONTENT TYPE COUNT:")
print(df["type"].value_counts())

print("\nCONTENT TYPE PERCENTAGE:")
print(df["type"].value_counts(normalize=True) * 100)

content_counts = df["type"].value_counts()


# =====================================
# 4. COUNTRY ANALYSIS
# =====================================

country_counts = (
    df["country"]
    .dropna()
    .str.split(", ")
    .explode()
    .value_counts()
)

print("\nTOP 10 COUNTRIES:")
print(country_counts.head(10))


# =====================================
# 5. GENRE ANALYSIS
# =====================================

genre_counts = (
    df["listed_in"]
    .dropna()
    .str.split(", ")
    .explode()
    .value_counts()
)

print("\nTOP 10 POPULAR GENRES:")
print(genre_counts.head(10))


# =====================================
# 6. RELEASE YEAR ANALYSIS
# =====================================

year_counts = df["release_year"].value_counts().sort_index()

print("\nRECENT 10 YEARS OF CONTENT:")
print(year_counts.tail(10))


# =====================================
# 7. TOP 10 COUNTRIES CHART
# =====================================

plt.figure(figsize=(10, 6))

country_counts.head(10).sort_values().plot(kind="barh")

plt.title("Top 10 Countries on Netflix")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.tight_layout()

plt.savefig("top_10_countries.png")
plt.show()
plt.close()


# =====================================
# 8. MOVIES VS TV SHOWS PIE CHART
# =====================================

plt.figure(figsize=(7, 7))

plt.pie(
    content_counts,
    labels=content_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Movies vs TV Shows on Netflix")
plt.tight_layout()

plt.savefig("content_type_pie_chart.png")
plt.show()
plt.close()


# =====================================
# 9. NETFLIX CONTENT BY RELEASE YEAR
# =====================================

plt.figure(figsize=(12, 6))

year_counts.plot(kind="line", marker="o")

plt.title("Netflix Content by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.grid(True)

plt.tight_layout()
plt.savefig("content_growth.png")
plt.show()
plt.close()


# =====================================
# 10. CONTENT RATING ANALYSIS
# =====================================

rating_counts = df["rating"].value_counts().head(10)

print("\nTOP 10 CONTENT RATINGS:")
print(rating_counts)

plt.figure(figsize=(10, 6))

rating_counts.sort_values().plot(kind="barh")

plt.title("Top 10 Netflix Content Ratings")
plt.xlabel("Number of Titles")
plt.ylabel("Rating")
plt.tight_layout()

plt.savefig("content_ratings.png")
plt.show()
plt.close()


# =====================================
# 11. MOVIE DURATION ANALYSIS
# =====================================

movies = df[df["type"] == "Movie"].copy()

movies["duration_minutes"] = (
    movies["duration"].str.replace(" min", "", regex=False)
)

movies["duration_minutes"] = pd.to_numeric(
    movies["duration_minutes"],
    errors="coerce"
)

print("\nMOVIE DURATION ANALYSIS:")
print(movies["duration_minutes"].describe())

plt.figure(figsize=(10, 6))

sns.histplot(
    movies["duration_minutes"].dropna(),
    bins=30,
    kde=True
)

plt.title("Distribution of Netflix Movie Durations")
plt.xlabel("Duration in Minutes")
plt.ylabel("Number of Movies")

plt.tight_layout()
plt.savefig("movie_duration.png")
plt.show()
plt.close()


# =====================================
# 12. TV SHOW SEASON ANALYSIS
# =====================================

tv_shows = df[df["type"] == "TV Show"].copy()

season_counts = tv_shows["duration"].value_counts().head(10)

print("\nTV SHOW SEASONS:")
print(season_counts)

plt.figure(figsize=(10, 6))

season_counts.sort_values().plot(kind="barh")

plt.title("Number of Seasons in Netflix TV Shows")
plt.xlabel("Number of TV Shows")
plt.ylabel("Seasons")

plt.tight_layout()
plt.savefig("tv_show_seasons.png")
plt.show()
plt.close()


# =====================================
# 13. CONTENT ADDED BY NETFLIX
# =====================================

df["date_added"] = pd.to_datetime(
    df["date_added"].str.strip(),
    format="%B %d, %Y",
    errors="coerce"
)

added_year_counts = (
    df["date_added"].dt.year.value_counts().sort_index()
)

print("\nCONTENT ADDED BY YEAR:")
print(added_year_counts)

plt.figure(figsize=(10, 6))

added_year_counts.plot(kind="line", marker="o")

plt.title("Netflix Content Added by Year")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.grid(True)

plt.tight_layout()
plt.savefig("content_added_by_year.png")
plt.show()
plt.close()


# =====================================
# 14. TOP 10 DIRECTORS
# =====================================

director_counts = (
    df["director"]
    .dropna()
    .str.split(", ")
    .explode()
    .value_counts()
)

print("\nTOP 10 DIRECTORS:")
print(director_counts.head(10))

plt.figure(figsize=(10, 6))

director_counts.head(10).sort_values().plot(kind="barh")

plt.title("Top 10 Directors on Netflix")
plt.xlabel("Number of Titles")
plt.ylabel("Director")

plt.tight_layout()
plt.savefig("top_10_directors.png")
plt.show()
plt.close()


# =====================================
# 15. MOVIES VS TV SHOWS BY RELEASE YEAR
# =====================================

type_year_counts = (
    df.groupby(["release_year", "type"])
    .size()
    .unstack(fill_value=0)
)

print("\nMOVIES VS TV SHOWS BY RELEASE YEAR:")
print(type_year_counts.tail(10))

type_year_counts.tail(20).plot(
    kind="line",
    figsize=(12, 6),
    marker="o"
)

plt.title("Movies vs TV Shows by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.grid(True)

plt.tight_layout()
plt.savefig("movies_vs_tv_shows.png")
plt.show()
plt.close()


# =====================================
# 16. FINAL EDA PROJECT SUMMARY
# =====================================

print("\n========== FINAL EDA SUMMARY ==========")

print("Total Netflix Titles:", len(df))
print("Total Movies:", len(movies))
print("Total TV Shows:", len(tv_shows))

print("Top Country:", country_counts.index[0])
print("Top Genre:", genre_counts.index[0])
print("Top Director:", director_counts.index[0])
print("Most Common Rating:", rating_counts.index[0])

print(
    "Average Movie Duration:",
    round(movies["duration_minutes"].mean(), 2),
    "minutes"
)

print("\nEDA ANALYSIS COMPLETED SUCCESSFULLY!")
