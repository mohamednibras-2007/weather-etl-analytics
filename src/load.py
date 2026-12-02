
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os


def load_weather():
    # Load database credentials from .env
    load_dotenv()

    DATABASE_URL = os.getenv("DATABASE_URL")

    if not DATABASE_URL:
        raise ValueError("DATABASE_URL is missing from .env")

    # Connect to PostgreSQL
    engine = create_engine(DATABASE_URL)

    # Read transformed dataset
    df = pd.read_csv("data/processed/weather_cleaned.csv")
    df["time"] = pd.to_datetime(df["time"])

    # Create table if it does not exist
    with engine.begin() as connection:
        connection.execute(text("""
            CREATE TABLE IF NOT EXISTS weather_data (
                id SERIAL PRIMARY KEY,
                time DATE NOT NULL,
                city VARCHAR(100) NOT NULL,
                latitude DOUBLE PRECISION,
                longitude DOUBLE PRECISION,
                temperature_2m_max DOUBLE PRECISION,
                temperature_2m_min DOUBLE PRECISION,
                precipitation_sum DOUBLE PRECISION,
                wind_speed_10m_max DOUBLE PRECISION,
                weather_code DOUBLE PRECISION,
                average_temperature DOUBLE PRECISION,
                temperature_range DOUBLE PRECISION,
                year INTEGER,
                month INTEGER,
                month_name VARCHAR(20),
                season VARCHAR(30),
                rainfall_category VARCHAR(30),
                UNIQUE(city, time)
            );
        """))

        # Clear previous data to avoid duplicates on reruns
        connection.execute(text("DELETE FROM weather_data"))

    # Insert transformed data
    df.to_sql(
        "weather_data",
        engine,
        if_exists="append",
        index=False,
        method="multi",
        chunksize=500
    )

    print("Data loaded successfully into PostgreSQL!")
    print("Records loaded:", len(df))

    engine.dispose()


if __name__ == "__main__":
    load_weather()
