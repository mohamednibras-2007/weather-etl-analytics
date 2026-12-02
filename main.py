
from src.extract import extract_weather
from src.transform import transform_weather
from src.load import load_weather


def main():
    print("\n========== WEATHER ETL PIPELINE ==========")

    print("\nSTEP 1: EXTRACTING WEATHER DATA")
    extract_weather()

    print("\nSTEP 2: TRANSFORMING AND CLEANING DATA")
    transform_weather()

    print("\nSTEP 3: LOADING DATA INTO POSTGRESQL")
    load_weather()

    print("\n========== PIPELINE COMPLETED ==========")


if __name__ == "__main__":
    main()
