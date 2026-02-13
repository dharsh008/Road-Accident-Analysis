# Road Accident Analysis Dashboard

## Overview
This project is a Road Accident Analysis Dashboard built with **Streamlit** and **Plotly**. It provides interactive visualizations to analyze accident data based on various factors such as location, weather, severity, and time.

## Features
- **Interactive Map**: Visualize accident hotspots.
- **Filters**: Filter data by City, Year, and Weather Condition.
- **Key Performance Indicators (KPIs)**: Total accidents, casualties, severity, and average speed.
- **Charts**:
  - Severity Distribution (Pie Chart)
  - Weather Impact (Bar Chart)
  - Monthly Trends (Line Chart)
  - Speed Distribution (Histogram)
  - Vehicle Type Analysis (Bar Chart)

## Setup and Run
1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Generate Data** (if `road_accidents.csv` is missing):
    ```bash
    python data_generator.py
    ```

3.  **Run the Dashboard**:
    ```bash
    streamlit run app.py
    ```

## Project Structure
- `app.py`: Main dashboard application.
- `data_generator.py`: Synthetic data generator.
- `requirements.txt`: Project dependencies.
- `road_accidents.csv`: The dataset (generated).
