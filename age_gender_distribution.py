# ==========================================================
# World Population Data Analysis
# Prodigy InfoTech Internship - Task 01
# ==========================================================

import pandas as pd
import matplotlib.pyplot as plt
import os

# ----------------------------------------------------------
# Create Output Folder
# ----------------------------------------------------------

output_folder = "output"

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# ----------------------------------------------------------
# Load Dataset
# ----------------------------------------------------------

df = pd.read_csv(
    "API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv",
    skiprows=4
)

print("=" * 60)
print("Dataset Loaded Successfully")
print("=" * 60)

print(df.head())

# ----------------------------------------------------------
# Dataset Information
# ----------------------------------------------------------

print("\nDataset Shape :", df.shape)

print("\nColumns :")
print(df.columns)

# ----------------------------------------------------------
# Remove Empty Rows
# ----------------------------------------------------------

df = df[df["Country Name"].notna()]

# ----------------------------------------------------------
# Remove Aggregated Regions
# ----------------------------------------------------------

regions = [
    "World",
    "High income",
    "Low income",
    "Lower middle income",
    "Upper middle income",
    "European Union",
    "OECD members",
    "IDA total",
    "IBRD only",
    "Arab World"
]

df = df[~df["Country Name"].isin(regions)]

# ----------------------------------------------------------
# Keep Required Columns
# ----------------------------------------------------------

population = df[["Country Name", "2023"]].copy()

population = population.dropna()

population["2023"] = population["2023"].astype(float)

# ==========================================================
# Chart 1
# Top 10 Most Populous Countries
# ==========================================================

top10 = population.sort_values(
    by="2023",
    ascending=False
).head(10)

plt.figure(figsize=(12,6))

plt.bar(
    top10["Country Name"],
    top10["2023"] / 1e9,
    color="steelblue",
    edgecolor="black"
)

plt.title("Top 10 Most Populous Countries (2023)")

plt.xlabel("Country")

plt.ylabel("Population (Billions)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    os.path.join(output_folder,
    "01_top10_population.png")
)

plt.show()

# ==========================================================
# Chart 2
# Population Histogram
# ==========================================================

plt.figure(figsize=(10,6))

plt.hist(
    population["2023"] / 1e6,
    bins=30,
    color="green",
    edgecolor="black"
)

plt.title("Distribution of Country Populations")

plt.xlabel("Population (Millions)")

plt.ylabel("Number of Countries")

plt.tight_layout()

plt.savefig(
    os.path.join(output_folder,
    "02_population_histogram.png")
)

plt.show()

# ==========================================================
# Chart 3
# India Population Trend
# ==========================================================

india = df[df["Country Name"] == "India"]

years = list(range(1960, 2024))

population_india = []

for year in years:

    population_india.append(
        india[str(year)].values[0] / 1e9
    )

plt.figure(figsize=(12,6))

plt.plot(
    years,
    population_india,
    color="red",
    linewidth=3
)

plt.title("India Population Growth (1960-2023)")

plt.xlabel("Year")

plt.ylabel("Population (Billions)")

plt.grid(True)

plt.tight_layout()

plt.savefig(
    os.path.join(output_folder,
    "03_india_population_trend.png")
)

plt.show()

# ==========================================================
# Chart 4
# China vs India Population Trend
# ==========================================================

china = df[df["Country Name"] == "China"]

population_china = []

for year in years:

    population_china.append(
        china[str(year)].values[0] / 1e9
    )

plt.figure(figsize=(12,6))

plt.plot(
    years,
    population_india,
    color="blue",
    linewidth=3,
    label="India"
)

plt.plot(
    years,
    population_china,
    color="red",
    linewidth=3,
    label="China"
)

plt.title("India vs China Population Growth (1960-2023)")

plt.xlabel("Year")

plt.ylabel("Population (Billions)")

plt.legend()

plt.grid(True)

plt.tight_layout()

plt.savefig(
    os.path.join(
        output_folder,
        "04_china_vs_india.png"
    )
)

plt.show()

# ==========================================================
# Chart 5
# Top 10 Population Growth (1960-2023)
# ==========================================================

growth_df = df[
    [
        "Country Name",
        "1960",
        "2023"
    ]
].copy()

growth_df = growth_df.dropna()

growth_df["Growth"] = (
    growth_df["2023"] -
    growth_df["1960"]
)

top_growth = growth_df.sort_values(
    by="Growth",
    ascending=False
).head(10)

plt.figure(figsize=(12,6))

plt.bar(
    top_growth["Country Name"],
    top_growth["Growth"] / 1e9,
    color="darkorange",
    edgecolor="black"
)

plt.title("Top 10 Countries by Population Growth (1960-2023)")

plt.xlabel("Country")

plt.ylabel("Population Growth (Billions)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    os.path.join(
        output_folder,
        "05_top10_growth.png"
    )
)

plt.show()

# ==========================================================
# Dataset Summary
# ==========================================================

print("\n" + "="*60)
print("WORLD POPULATION DATA ANALYSIS SUMMARY")
print("="*60)

print(f"Total Countries : {len(df)}")
print(f"Latest Year     : 2023")

largest = top10.iloc[0]

print(f"\nMost Populous Country : {largest['Country Name']}")
print(f"Population            : {largest['2023']:,.0f}")

print("\nGenerated Files")

print("✔ 01_top10_population.png")
print("✔ 02_population_histogram.png")
print("✔ 03_india_population_trend.png")
print("✔ 04_china_vs_india.png")
print("✔ 05_top10_growth.png")

print("\nSaved inside 'output' folder.")

print("\nAnalysis Completed Successfully!")

print("="*60)
