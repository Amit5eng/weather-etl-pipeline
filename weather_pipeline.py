import os
import requests
import pandas as pd
import numpy as np
from datetime import datetime

# Configuration
API_KEY = os.getenv("WEATHER_API_KEY")
CITIES = ["Mumbai", "London", "New York", "Tokyo"]

# 1. EXTRACT STAGE
def extract_data():
    raw_data_list = []
    
    for city in CITIES:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
            raw_data_list.append(data)
        else:
            print(f"Failed to fetch data for {city}. Status code: {response.status_code}")
            print("Note: New API keys can take some time to activate. If it's 401, wait a few minutes.")
            
    return raw_data_list

# 2. TRANSFORM STAGE
def transform_data(raw_data):
    extracted_records = []
    
    for item in raw_data:
        record = {
            "city": item["name"],
            "country": item["sys"]["country"],
            "temperature_c": item["main"]["temp"],
            "humidity": item["main"]["humidity"],
            "condition": item["weather"][0]["description"]
        }
        extracted_records.append(record)
    
    df = pd.DataFrame(extracted_records)
    df["extracted_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # NumPy operation to flag high humidity areas
    df["humidity_level"] = np.where(df["humidity"] > 70, "High", "Normal")
    
    return df

# 3. LOAD STAGE
def load_data(df):
    file_path = "weather_history.csv"
    
    try:
        # Fixed: 'os' is now imported properly at the top
        file_exists = os.path.exists(file_path)
        
        # Appends rows smoothly without writing duplicate headers
        df.to_csv(file_path, mode='a', index=False, header=not file_exists)
        
        print(f"\n--- LOAD STAGE SUCCESSFUL ---")
        print(f"Successfully appended {len(df)} rows into '{file_path}'\n")
        
    except Exception as e:
        print(f"Error occurred during the Load stage: {e}")

# ORCHESTRATION PIPELINE
if __name__ == "__main__":
    print("Starting Weather Data Pipeline...")
    
    # Run Extract
    raw_json_data = extract_data()
    
    if raw_json_data:
        # Run Transform
        cleaned_dataframe = transform_data(raw_json_data)
        
        print("\n--- Cleaned Data Ready to Load ---")
        print(cleaned_dataframe)
        print("-" * 35)
        
        # Run Load
        load_data(cleaned_dataframe)
        
    print("Pipeline execution completed.")