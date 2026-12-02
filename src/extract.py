"""
This file extracts daily maximum and minimum temperatures, rainfall, maximum wind speed and 
weather codes for five cities throughout 2025. 
This gives us approximately 1,825 city-day records for analysis.
"""

import requests
import pandas as pd
from pathlib import Path
import time

# Open-Meteo historical weather API
API_URL = "https://archive-api.open-meteo.com/v1/archive"

# Cities included in our analysis
CITIES = {
    "Chennai": (13.0827, 80.2707),
    "Madurai": (9.9252, 78.1198),
    "Coimbatore": (11.0168, 76.9558),
    "Bengaluru": (12.9716, 77.5946),
    "Hyderabad": (17.3850, 78.4867)
}

START_DATE = "2025-01-01"
END_DATE = "2025-12-31"

DAILY_VARIABLES = [
    "temperature_2m_max",
    "temperature_2m_min",
    "precipitation_sum",
    "wind_speed_10m_max",
    "weather_code"
]

def extract_weather():
    all_data = []

    for city, coordinates in CITIES.items():
        latitude, longitude = coordinates

        params = {
            "latitude": latitude,
            "longitude": longitude,
            "start_date": START_DATE,
            "end_date": END_DATE,
            "daily": ",".join(DAILY_VARIABLES),
            "timezone": "Asia/Kolkata"
        }

        print(f"Fetching weather data for {city}...")

        response = requests.get(API_URL, params=params, timeout=30)
        response.raise_for_status()

        weather = response.json()

        city_df = pd.DataFrame(weather["daily"])
        city_df["city"] = city
        city_df["latitude"] = latitude
        city_df["longitude"] = longitude

        all_data.append(city_df)

        time.sleep(1)

    final_df = pd.concat(all_data, ignore_index=True)

    output_path = Path("data/raw/weather_raw.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    final_df.to_csv(output_path, index=False)

    print("\nExtraction completed successfully!")
    print(f"Total records: {len(final_df)}")
    print(f"Saved to: {output_path}")

if __name__ == "__main__":
    extract_weather()