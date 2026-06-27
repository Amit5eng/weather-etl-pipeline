# Weather Data ETL Pipeline

A simple, automated Python-based ETL (Extract, Transform, Load) pipeline that fetches real-time weather data for global cities, processes it, and stores it for analysis.

## 🚀 Project Overview
This project demonstrates a core Data Engineering workflow by building a local ETL pipeline:
1. **Extract**: Fetch current weather metrics (temperature, humidity, description) for cities (Mumbai, London, New York, Tokyo) from the OpenWeatherMap API using `requests`.
2. **Transform**: Clean and restructure the raw JSON response using `pandas`, stamp it with an execution timestamp, and utilize `numpy` to flag areas experiencing high humidity (>70%).
3. **Load**: Appends the structured dataset into a persistent local `weather_history.csv` file without duplicating headers.

## 🛠️ Tech Stack
* **Language:** Python
* **Libraries:** Pandas, NumPy, Requests, OS, Datetime
* **Data Format:** JSON (API Source), CSV (Target Storage)

## 📦 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Amit5eng/weather-etl-pipeline.git](https://github.com/Amit5eng/weather-etl-pipeline.git)
   cd weather-etl-pipeline
