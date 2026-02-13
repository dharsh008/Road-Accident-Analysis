import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_data(num_records=1000):
    # Seed for reproducibility
    np.random.seed(42)
    random.seed(42)

    # Date and Time
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2023, 12, 31)
    date_range = [start_date + timedelta(days=x) for x in range((end_date - start_date).days + 1)]
    
    dates = [random.choice(date_range) for _ in range(num_records)]
    times = [f"{random.randint(0, 23):02d}:{random.randint(0, 59):02d}" for _ in range(num_records)]

    # Locations (approximate coordinates for some Indian cities as example context, or generic)
    cities = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix']
    # Lat/Lon ranges for these cities approx
    city_coords = {
        'New York': (40.7128, -74.0060),
        'Los Angeles': (34.0522, -118.2437),
        'Chicago': (41.8781, -87.6298),
        'Houston': (29.7604, -95.3698),
        'Phoenix': (33.4484, -112.0740)
    }

    locations = [random.choice(cities) for _ in range(num_records)]
    latitudes = []
    longitudes = []

    for loc in locations:
        base_lat, base_lon = city_coords[loc]
        # Add small random variation to simulate different spots in the city
        latitudes.append(base_lat + random.uniform(-0.05, 0.05))
        longitudes.append(base_lon + random.uniform(-0.05, 0.05))

    # Weather Conditions
    weather_conditions = ['Clear', 'Rainy', 'Foggy', 'Snowy', 'Cloudy']
    weights_weather = [0.5, 0.2, 0.1, 0.05, 0.15]
    weather = random.choices(weather_conditions, weights=weights_weather, k=num_records)

    # Vehicle Type
    vehicle_types = ['Car', 'Truck', 'Motorcycle', 'Bus', 'Bicycle']
    weights_vehicle = [0.6, 0.15, 0.15, 0.05, 0.05]
    vehicles = random.choices(vehicle_types, weights=weights_vehicle, k=num_records)

    # Speed
    speed_limits = [30, 40, 50, 60, 70]
    speeds_limit = [random.choice(speed_limits) for _ in range(num_records)]
    actual_speeds = []
    for limit in speeds_limit:
        # Simulate speeding: some below, some abve
        actual_speeds.append(int(np.random.normal(limit, 10)))

    # Severity and Casualties
    severities = ['Minor', 'Major', 'Fatal']
    weights_severity = [0.7, 0.25, 0.05]
    severity = random.choices(severities, weights=weights_severity, k=num_records)

    casualties = []
    for sev in severity:
        if sev == 'Minor':
            casualties.append(random.randint(0, 1))
        elif sev == 'Major':
            casualties.append(random.randint(1, 4))
        else: # Fatal
            casualties.append(random.randint(1, 10))

    # Create DataFrame
    df = pd.DataFrame({
        'Date': dates,
        'Time': times,
        'City': locations,
        'Latitude': latitudes,
        'Longitude': longitudes,
        'Weather_Condition': weather,
        'Vehicle_Type': vehicles,
        'Speed_Limit': speeds_limit,
        'Actual_Speed': actual_speeds,
        'Severity': severity,
        'Number_of_Casualties': casualties
    })

    # Sort by date
    df.sort_values(by='Date', inplace=True)
    
    # Save to CSV
    df.to_csv('road_accidents.csv', index=False)
    print(f"Dataset generated with {num_records} records: road_accidents.csv")

if __name__ == "__main__":
    generate_data()
