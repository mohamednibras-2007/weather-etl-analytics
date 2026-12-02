
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

RAW_FILE = "data/raw/weather_raw.csv"
PROCESSED_FILE = "data/processed/weather_cleaned.csv"

def transform_weather():
    print("Loading raw weather data...")

    df = pd.read_csv(RAW_FILE)

    # 1. Standardize column names
    df.columns = df.columns.str.strip().str.lower()

    # 2. Standardize city names
    df["city"] = df["city"].astype(str).str.strip().str.title()

    # 3. Convert data types
    df["time"] = pd.to_datetime(df["time"], errors="coerce")

    numeric_columns = [
        "temperature_2m_max",
        "temperature_2m_min",
        "precipitation_sum",
        "wind_speed_10m_max",
        "weather_code",
        "latitude",
        "longitude"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # 4. Remove duplicates
    df.drop_duplicates(subset=["city", "time"], inplace=True)

    # 5. Handle missing values
    df.dropna(
        subset=["city", "time", "temperature_2m_max",
                "temperature_2m_min"],
        inplace=True
    )

    df["precipitation_sum"] = df["precipitation_sum"].fillna(0)
    df["wind_speed_10m_max"] = df["wind_speed_10m_max"].fillna(0)

    # 6. Validate data
    df = df[
        (df["temperature_2m_max"] >= -50) &
        (df["temperature_2m_max"] <= 60) &
        (df["temperature_2m_min"] >= -50) &
        (df["temperature_2m_min"] <= 60) &
        (df["precipitation_sum"] >= 0) &
        (df["wind_speed_10m_max"] >= 0)
    ]

    # 7. Feature engineering
    df["average_temperature"] = (
        df["temperature_2m_max"] + df["temperature_2m_min"]
    ) / 2

    df["temperature_range"] = (
        df["temperature_2m_max"] - df["temperature_2m_min"]
    )

    df["year"] = df["time"].dt.year
    df["month"] = df["time"].dt.month
    df["month_name"] = df["time"].dt.strftime("%B")

    df["season"] = df["month"].map({
        12: "Winter", 1: "Winter", 2: "Winter",
        3: "Summer", 4: "Summer", 5: "Summer",
        6: "Monsoon", 7: "Monsoon", 8: "Monsoon",
        9: "Monsoon", 10: "Post-Monsoon", 11: "Post-Monsoon"
    })

    df["rainfall_category"] = pd.cut(
        df["precipitation_sum"],
        bins=[-0.01, 0, 2.5, 15, 50, float("inf")],
        labels=["No Rain", "Light", "Moderate", "Heavy", "Very Heavy"]
    )

    # 8. Save cleaned dataset
    Path("data/processed").mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_FILE, index=False)

    print("\nTransformation completed!")
    print("Final records:", len(df))
    print("\nMissing values:\n", df.isnull().sum())
    print("\nDataset information:")
    print(df.info())

    # 9. Visualizations
    Path("data/processed/charts").mkdir(parents=True, exist_ok=True)

    sns.set_theme(style="whitegrid")

    # Average temperature by city
    plt.figure(figsize=(9, 5))
    sns.barplot(data=df, x="city", y="average_temperature",
                estimator="mean", errorbar=None)
    plt.title("Average Temperature by City")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig("data/processed/charts/average_temperature.png")
    plt.close()

    # Monthly rainfall
    monthly = df.groupby("month", as_index=False)["precipitation_sum"].mean()

    plt.figure(figsize=(9, 5))
    sns.lineplot(data=monthly, x="month", y="precipitation_sum", marker="o")
    plt.title("Average Daily Rainfall by Month")
    plt.xlabel("Month")
    plt.ylabel("Rainfall (mm)")
    plt.tight_layout()
    plt.savefig("data/processed/charts/monthly_rainfall.png")
    plt.close()

    # Temperature comparison
    plt.figure(figsize=(9, 5))
    sns.boxplot(data=df, x="city", y="average_temperature")
    plt.title("Temperature Distribution Across Cities")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig("data/processed/charts/temperature_distribution.png")
    plt.close()

    print("\nCharts saved in data/processed/charts/")

if __name__ == "__main__":
    transform_weather()