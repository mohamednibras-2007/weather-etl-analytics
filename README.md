# Weather Trends Analytics – ETL Pipeline

## 1. Project Overview

Weather conditions have a significant impact on everyday activities such as agriculture, transportation, outdoor events, and urban planning. Understanding how temperature, rainfall, and wind conditions change over time can help people and organizations make better decisions.

This project focuses on building an **ETL (Extract, Transform, Load) pipeline** to collect, clean, process, and analyse historical weather data from different cities in India.

Weather data is collected using the Open-Meteo Historical Weather API. Python libraries are then used to clean and transform the collected data, generate useful features, and create visualizations. Finally, the processed dataset is stored in PostgreSQL, where SQL queries are used to identify weather patterns and generate meaningful insights.

The project demonstrates how raw data can be converted into structured information that is useful for analysis and decision-making.

## 2. Project Objectives

The main objectives of this project are:

- To extract historical weather data from a real-world API.
- To clean and validate the collected dataset.
- To handle missing values and remove duplicate records where necessary.
- To create additional features for better analysis.
- To visualize temperature and rainfall patterns.
- To store the processed data in a PostgreSQL database.
- To perform business-oriented analysis using SQL queries and window functions.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Requests | Fetching data from the API |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| PostgreSQL | Storing structured weather data |
| SQLAlchemy | Connecting Python with PostgreSQL |
| Psycopg2 | PostgreSQL database driver |
| Python-dotenv | Managing database credentials |

## 4. Data Source

The project uses the **Open-Meteo Historical Weather API**.

API: https://archive-api.open-meteo.com/v1/archive

Historical weather data was collected for the following five cities:

1. Chennai
2. Madurai
3. Coimbatore
4. Bengaluru
5. Hyderabad

The dataset covers the period from **January 1, 2025, to December 31, 2025**.

The following weather attributes were extracted:

- Maximum daily temperature (°C)
- Minimum daily temperature (°C)
- Daily precipitation (mm)
- Maximum wind speed (km/h)
- Weather code
- Date
- City name
- Geographic coordinates

A total of **1,825 records** were extracted, representing 365 days of weather observations for five cities.

## 5. ETL Pipeline Architecture

The project follows three major stages:

### 5.1 Extraction

The extraction stage retrieves historical weather information from the Open-Meteo API using Python's Requests library.

The API is accessed separately for each city using its latitude and longitude. The responses are converted into Pandas DataFrames and combined into a single dataset.

The extracted data is stored in:

`data/raw/weather_raw.csv`

### 5.2 Transformation and Cleaning

The transformation stage uses Pandas, NumPy, Matplotlib, and Seaborn to prepare the raw dataset for analysis.

The following operations are performed:

**Data Cleaning:**

- Standardizing column names by converting them to lowercase.
- Standardizing city names.
- Converting date columns into appropriate datetime formats.
- Converting numerical attributes into appropriate numeric data types.
- Identifying and removing duplicate city-date records.
- Handling missing precipitation and wind-speed values.
- Removing records with missing essential fields.
- Validating temperature, precipitation, and wind-speed values to ensure they fall within reasonable ranges.

**Feature Engineering:**

Additional columns are created to make the dataset more useful for analysis:

- `average_temperature` – Average of maximum and minimum daily temperatures.
- `temperature_range` – Difference between maximum and minimum temperatures.
- `year` – Extracted year from the date.
- `month` – Extracted month number.
- `month_name` – Name of the month.
- `season` – Classification into Winter, Summer, Monsoon, and Post-Monsoon.
- `rainfall_category` – Classification of rainfall into No Rain, Light, Moderate, Heavy, and Very Heavy.

The cleaned dataset is saved as:

`data/processed/weather_cleaned.csv`

**Data Visualization:**

Three visualizations are generated to understand the weather patterns:

1. Average Temperature by City
2. Average Daily Rainfall by Month
3. Temperature Distribution Across Cities

These visualizations are saved in:

`data/processed/charts/`

### 5.3 Loading

The loading stage uses SQLAlchemy and Psycopg2 to connect Python with PostgreSQL.

A database named `weather_analytics` is used to store the processed dataset.

A table named `weather_data` is created, and the cleaned records are inserted into it.

A unique constraint on the combination of city and date helps maintain record uniqueness.

The loading process makes the data available for further analysis through SQL queries.

## 6. Database Analysis and Business Queries

After loading the processed data into PostgreSQL, SQL queries are used to explore weather patterns and answer meaningful analytical questions.

The following seven queries were implemented:

### Query 1: Average Temperature by City

Calculates the average temperature recorded in each city and ranks cities based on their average temperature.

**SQL concepts:** AVG(), GROUP BY, ORDER BY.

### Query 2: Top 10 Highest Rainfall Days

Identifies the ten days with the highest recorded precipitation across all five cities.

**SQL concepts:** ORDER BY, LIMIT.

### Query 3: Monthly Average Temperature by City

Analyses monthly temperature patterns for each city to understand seasonal and monthly variations.

**SQL concepts:** AVG(), GROUP BY, ORDER BY.

### Query 4: Ranking Cities by Average Temperature

Ranks cities according to their average temperature.

**SQL concepts:** RANK(), window functions, GROUP BY.

### Query 5: Cumulative Rainfall Comparison

Calculates cumulative rainfall over time separately for each city.

**SQL concepts:** SUM() OVER(), PARTITION BY, ORDER BY.

### Query 6: Highest Temperature Recorded in Each City

Identifies the date on which each city recorded its highest maximum temperature.

**SQL concepts:** ROW_NUMBER(), PARTITION BY, subqueries.

### Query 7: Seasonal Rainfall Comparison

Calculates total rainfall for each city across different seasons to compare rainfall patterns.

**SQL concepts:** SUM(), GROUP BY, ORDER BY.

These queries help demonstrate how SQL can be used to convert a stored dataset into useful business and analytical information.

## 7. Project Structure

The project is organized into separate folders to keep the code, datasets, visualizations, and SQL queries properly structured.

```text
weather-etl-project/
│
├── data/
│   ├── raw/
│   │   └── weather_raw.csv
│   │
│   └── processed/
│       ├── weather_cleaned.csv
│       └── charts/
│           ├── average_temperature.png
│           ├── monthly_rainfall.png
│           └── temperature_distribution.png
│
├── notebooks/
│
├── src/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── sql/
│   └── business_queries.sql
│
├── venv/
├── .env
├── .gitignore
├── requirements.txt
├── main.py
└── README.md
```

## 8. How to Run the Project

Follow these steps to execute the ETL pipeline.

### Step 1: Clone or download the project

Open the project directory in Visual Studio Code.

### Step 2: Install dependencies

Install the required Python libraries using:

```bash
pip install -r requirements.txt
```

### Step 3: Configure the database connection

Create a PostgreSQL database named:

`weather_analytics`

Configure the `.env` file with your PostgreSQL connection details:

```env
DATABASE_URL=postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/weather_analytics
```

Replace `YOUR_PASSWORD` with your PostgreSQL password.

### Step 4: Run the complete pipeline

Execute the following command from the project root directory:

```bash
python main.py
```

The pipeline automatically performs extraction, transformation, and loading in sequence.

### Step 5: Execute SQL queries

Open pgAdmin 4, connect to the `weather_analytics` database, and execute the queries available in:

`sql/business_queries.sql`

## 9. Conclusion

This project demonstrates the complete process of building an ETL pipeline using real-world weather data.

Starting with data extraction from an external API, the project applies data cleaning, validation, transformation, and feature engineering before storing the processed information in PostgreSQL.

The SQL analysis stage demonstrates how structured data can be used to identify temperature trends, rainfall patterns, city rankings, and seasonal variations.

Through this project, practical experience was gained in working with APIs, Python data-processing libraries, database integration, SQL queries, and data visualization.

Overall, the project highlights the importance of ETL pipelines in converting raw data into meaningful and useful information.

---

**Project:** Weather Trends Analytics – ETL Pipeline  
**Course:** Foundations of Data Engineering  
**University:** Sai University