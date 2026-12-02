
-- 1. Average temperature for each city
SELECT
    city,
    ROUND(AVG(average_temperature)::numeric, 2) AS avg_temperature
FROM weather_data
GROUP BY city
ORDER BY avg_temperature DESC;

-- 2. Top 10 highest rainfall days
SELECT
    city,
    time,
    precipitation_sum
FROM weather_data
ORDER BY precipitation_sum DESC
LIMIT 10;

-- 3. Monthly average temperature by city
SELECT
    city,
    month,
    month_name,
    ROUND(AVG(average_temperature)::numeric, 2) AS avg_temperature
FROM weather_data
GROUP BY city, month, month_name
ORDER BY city, month;

-- 4. Rank cities based on average temperature
SELECT
    city,
    ROUND(AVG(average_temperature)::numeric, 2) AS avg_temperature,
    RANK() OVER (
        ORDER BY AVG(average_temperature) DESC
    ) AS temperature_rank
FROM weather_data
GROUP BY city;

-- 5. Compare rainfall between cities using window functions
SELECT
    city,
    time,
    precipitation_sum,
    SUM(precipitation_sum) OVER (
        PARTITION BY city
        ORDER BY time
    ) AS cumulative_rainfall
FROM weather_data;

-- 6. Find the highest temperature recorded for each city
SELECT
    city,
    time,
    temperature_2m_max
FROM (
    SELECT
        city,
        time,
        temperature_2m_max,
        ROW_NUMBER() OVER (
            PARTITION BY city
            ORDER BY temperature_2m_max DESC
        ) AS rn
    FROM weather_data
) ranked
WHERE rn = 1;

-- 7. Seasonal rainfall comparison
SELECT
    city,
    season,
    ROUND(SUM(precipitation_sum)::numeric, 2) AS total_rainfall
FROM weather_data
GROUP BY city, season
ORDER BY city, total_rainfall DESC;