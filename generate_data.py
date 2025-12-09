import pandas as pd
import random
from datetime import datetime, timedelta
import os
import logging
from dotenv import load_dotenv


logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


load_dotenv()
NUM_RECORDS = int(os.getenv("NUM_RECORDS", 5000))
START_DATE = datetime(2024, 1, 1)
WEATHER_FILE = os.getenv("WEATHER_FILENAME", "weather_messy.csv")
TRAFFIC_FILE = os.getenv("TRAFFIC_FILENAME", "traffic_messy.csv")



def generate_messy_weather():
    logger.info(f"Generating {NUM_RECORDS} weather records...")
    
    data = []
    condition_list = ['Clear', 'Rain', 'Fog', 'Storm', 'Snow']
    
    for i in range(NUM_RECORDS):
        # ID: 5001... Duplicates present. Some NULLs.
        if i > 0 and random.random() < 0.05:
            # Duplicate
            wid = random.randint(1, i)
        elif random.random() < 0.01:
            wid = None
        else:
            wid = i + 1
            
        date = START_DATE + timedelta(hours=random.randint(0, 24*30))
        # Standard: YYYY-MM-DD HH:MM
        date_str = date.strftime("%Y-%m-%d %H:%M")
        
        # Introduce Date Messiness
        is_date_bad = False
        if random.random() < 0.01: 
            date_str = random.choice(["Unknown", "2099-13-40", "NULL"])
            is_date_bad = True

        # Season: Winter/Spring/Summer/Autumn
        # Simple derivation based on month
        month = date.month
        if month in [12, 1, 2]: correct_season = 'Winter'
        elif month in [3, 4, 5]: correct_season = 'Spring'
        elif month in [6, 7, 8]: correct_season = 'Summer'
        else: correct_season = 'Autumn'
        
        season = correct_season
        
        # Rule: Some NULL or inconsistent season entries due to bad date formats
        if is_date_bad:
             season = random.choice([None, "Unknown", "Winter"]) 
        elif random.random() < 0.01:
             # Random inconsistencies (rare) even if date is good
             season = None
        
        # Temp: Winter -5 to 15, Summer 10 to 35
        # Outliers: -30, 60. Some NULLs.
        if random.random() < 0.95:
            if correct_season == 'Winter':
                temp = round(random.uniform(-5, 15), 1)
            elif correct_season == 'Summer':
                temp = round(random.uniform(10, 35), 1)
            else:
                temp = round(random.uniform(0, 25), 1)
        else:
            temp = random.choice([-30, 60, float('nan')])
            
        # Humidity: 20-100%, Outliers -10, 150
        if random.random() < 0.95:
            humidity = random.randint(20, 100)
        else:
            humidity = random.choice([-10, 150, float('nan')])
            
        # Rain: 0-50mm, Outliers 120+
        if random.random() < 0.95:
            rain = round(random.uniform(0, 50), 1)
        else:
            rain = random.choice([120.0, 150.0, float('nan')])
            
        # Wind: 0-80, Outliers 200+
        if random.random() < 0.95:
            wind = round(random.uniform(0, 80), 1)
        else:
            wind = random.choice([200.0, 250.0, float('nan')])
        
        # Vis: 50-10000, Extreme 50000
        if random.random() < 0.95:
            vis = random.randint(50, 10000)
        else:
            vis = random.choice([50000, "Unknown", float('nan')])
            
        data.append({
            'weather_id': wid,
            'date_time': date_str,
            'city': random.choices(['London', None], weights=[99, 1])[0], # Standard: London 99%, None 1%
            'season': season,
            'temperature_c': temp,
            'humidity_percent': humidity,
            'rain_mm': rain,
            'wind_speed_kmh': wind,
            'visibility_m': vis,
            'weather_condition': random.choice(condition_list + [None]),
            'air_pressure_hpa': random.choice([round(random.uniform(950, 1050), 1), None])
        })
    return pd.DataFrame(data)

def generate_messy_traffic():
    logger.info(f"Generating {NUM_RECORDS} traffic records...")
    data = []
    cities = ['London'] # PDF Standard: London
    areas = ['Camden', 'Chelsea', 'Islington', 'Southwark', 'Kensington'] # PDF Examples
    
    for i in range(NUM_RECORDS):
        # Rule: 9001... Duplicates present. Some NULLs.
        # ID: Sequential with scattered duplicates (2-5% chance)
        if i > 0 and random.random() < 0.05:
            # Duplicate
            tid = random.randint(1, i)
        elif random.random() < 0.01:
            tid = None
        else:
            tid = i + 1
            
        date = START_DATE + timedelta(hours=random.randint(0, 24*30))
        # Rule: Format variations (handled as string here, standardized in ETL)
        date_str = date.strftime("%Y-%m-%d %H:%M:%S")
        if random.random() < 0.01: date_str = "TBD" # Invalid/Garbage
        
        # Rule: 0-5,000. 
        # Extreme: 20,000+. Some NULLs.
        if random.random() < 0.95:
            count = random.randint(0, 5000)
        else:
            count = random.choice([20000, 25000, float('nan')])
            
        # Rule: 3-120 km/h.
        # Invalid: Negative. Some NULLs.
        if random.random() < 0.95:
            speed = round(random.uniform(3, 120), 1)
        else:
            speed = random.choice([-10.0, -50.0, float('nan')])
            
        # Rule: 0-10 accidents.
        # Extreme: 50+. Some NULLs.
        if random.random() < 0.98:
            accidents = random.randint(0, 10)
        else:
            accidents = random.choice([50, float('nan')])

        data.append({
            'traffic_id': tid,
            'date_time': date_str,
            'city': random.choices(['London', None], weights=[99, 1])[0], # Standard: London 99%, None 1%
            'area': random.choice(areas + [None]),
            'vehicle_count': count,
            'avg_speed_kmh': speed,
            'accident_count': accidents,
            'congestion_level': random.choice(['Low', 'Medium', 'High', None]),
            'road_condition': random.choice(['Dry', 'Wet', 'Snowy', 'Damaged', None]),
            'visibility_m': random.choice([random.randint(50, 10000), 50000, None])
        })
    return pd.DataFrame(data)

if __name__ == "__main__":
    raw_dir = os.getenv("DATA_RAW_DIR", "data/raw")
    os.makedirs(raw_dir, exist_ok=True)
    
    weather_df = generate_messy_weather()
    weather_path = os.path.join(raw_dir, WEATHER_FILE)
    weather_df.to_csv(weather_path, index=False)
    logger.info(f"Saved {weather_path}")
    
    traffic_df = generate_messy_traffic()
    traffic_path = os.path.join(raw_dir, TRAFFIC_FILE)
    traffic_df.to_csv(traffic_path, index=False)
    logger.info(f"Saved {traffic_path}")
