
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# =====================================
# 1. LOAD DATASET
# =====================================

df = px.data.gapminder()

print("FIRST 5 RECORDS:")
print(df.head())

print("\nDATASET INFORMATION:")
df.info()

print("\nDATASET SHAPE:")
print(df.shape)

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())


# =====================================
# 2. CONTINENT-WISE POPULATION ANALYSIS
# =====================================

latest_year = df["year"].max()

latest_data = df[df["year"] == latest_year]

continent_population = latest_data.groupby("continent")["pop"].sum()

print("\nCONTINENT-WISE POPULATION:")
print(continent_population)

plt.figure(figsize=(10, 6))

continent_population.plot(kind="bar")

plt.title("Population by Continent in 2007")
plt.xlabel("Continent")
plt.ylabel("Population")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("continent_population.png")
plt.show()
plt.close()


# =====================================
# 3. LIFE EXPECTANCY ANALYSIS
# =====================================

life_expectancy = df.groupby("year")["lifeExp"].mean()

print("\nAVERAGE LIFE EXPECTANCY BY YEAR:")
print(life_expectancy)

plt.figure(figsize=(10, 6))

life_expectancy.plot(kind="line", marker="o")

plt.title("Average Life Expectancy Over Time")
plt.xlabel("Year")
plt.ylabel("Average Life Expectancy")
plt.grid(True)

plt.tight_layout()
plt.savefig("life_expectancy.png")
plt.show()
plt.close()


# =====================================
# 4. GDP PER CAPITA ANALYSIS
# =====================================

gdp_by_continent = df.groupby("continent")["gdpPercap"].mean()

print("\nAVERAGE GDP PER CAPITA BY CONTINENT:")
print(gdp_by_continent)

plt.figure(figsize=(10, 6))

gdp_by_continent.sort_values().plot(kind="barh")

plt.title("Average GDP Per Capita by Continent")
plt.xlabel("GDP Per Capita")
plt.ylabel("Continent")

plt.tight_layout()
plt.savefig("gdp_by_continent.png")
plt.show()
plt.close()


# =====================================
# 5. POPULATION DISTRIBUTION
# =====================================

plt.figure(figsize=(10, 6))

sns.histplot(df["pop"], bins=30, kde=True)

plt.title("Population Distribution")
plt.xlabel("Population")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("population_distribution.png")
plt.show()
plt.close()


# =====================================
# 6. LIFE EXPECTANCY BY CONTINENT
# =====================================

plt.figure(figsize=(10, 6))

sns.boxplot(data=df, x="continent", y="lifeExp")

plt.title("Life Expectancy Distribution by Continent")
plt.xlabel("Continent")
plt.ylabel("Life Expectancy")

plt.tight_layout()
plt.savefig("life_expectancy_continent.png")
plt.show()
plt.close()


# =====================================
# 7. GDP VS LIFE EXPECTANCY
# =====================================

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="gdpPercap",
    y="lifeExp",
    hue="continent"
)

plt.title("GDP Per Capita vs Life Expectancy")
plt.xlabel("GDP Per Capita")
plt.ylabel("Life Expectancy")

plt.tight_layout()
plt.savefig("gdp_vs_life_expectancy.png")
plt.show()
plt.close()


# =====================================
# 8. TOP 10 COUNTRIES BY POPULATION
# =====================================

top_countries = latest_data.nlargest(10, "pop")

print("\nTOP 10 COUNTRIES BY POPULATION:")
print(top_countries[["country", "pop"]])

plt.figure(figsize=(10, 6))

sns.barplot(
    data=top_countries,
    x="pop",
    y="country"
)

plt.title("Top 10 Most Populous Countries in 2007")
plt.xlabel("Population")
plt.ylabel("Country")

plt.tight_layout()
plt.savefig("top_10_countries_population.png")
plt.show()
plt.close()


# =====================================
# 9. INTERACTIVE GDP VISUALIZATION
# =====================================

fig = px.scatter(
    df,
    x="gdpPercap",
    y="lifeExp",
    color="continent",
    size="pop",
    hover_name="country",
    animation_frame="year",
    title="Interactive GDP vs Life Expectancy"
)

fig.write_html("interactive_gdp_visualization.html")

fig.show()


# =====================================
# 10. FINAL PROJECT SUMMARY
# =====================================

print("\n========== FINAL PROJECT SUMMARY ==========")

print("Total Records:", len(df))

print("Total Countries:", df["country"].nunique())

print("Total Continents:", df["continent"].nunique())

print("Latest Year:", latest_year)

print(
    "Highest Average Life Expectancy:",
    round(life_expectancy.max(), 2)
)

print(
    "Highest Average GDP Per Capita:",
    gdp_by_continent.idxmax()
)

print("\nDATA VISUALIZATION COMPLETED SUCCESSFULLY!")
