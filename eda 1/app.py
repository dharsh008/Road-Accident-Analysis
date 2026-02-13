import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Set page configuration
st.set_page_config(page_title="Road Accident Analysis Dashboard", layout="wide")

# Load data
@st.cache_data
def load_data():
    try:
        df = pd.read_csv('road_accidents.csv')
        df['Date'] = pd.to_datetime(df['Date'])
        return df
    except FileNotFoundError:
        st.error("Dataset not found. Please run 'data_generator.py' to generate data first.")
        return pd.DataFrame()

df = load_data()

if df.empty:
    st.stop()

# Title
st.title("🚗 Road Accident Analysis Dashboard")
st.markdown("Exploratory Data Analysis of road accidents to identify patterns and improve safety.")

# Sidebar Filters
st.sidebar.header("Filter Options")

# City Filter
cities = ['All'] + sorted(df['City'].unique().tolist())
selected_city = st.sidebar.selectbox("Select City", cities)

# Year Filter (Synthetic data is 2023 only, but good for scalability)
years = ['All'] + sorted(df['Date'].dt.year.unique().tolist())
selected_year = st.sidebar.selectbox("Select Year", years)

# Weather Filter
weather_conditions = ['All'] + sorted(df['Weather_Condition'].unique().tolist())
selected_weather = st.sidebar.selectbox("Select Weather Condition", weather_conditions)

# Filter Logic
filtered_df = df.copy()

if selected_city != 'All':
    filtered_df = filtered_df[filtered_df['City'] == selected_city]

if selected_year != 'All':
    filtered_df = filtered_df[filtered_df['Date'].dt.year == selected_year]

if selected_weather != 'All':
    filtered_df = filtered_df[filtered_df['Weather_Condition'] == selected_weather]

# KPIs
col1, col2, col3, col4 = st.columns(4)
total_accidents = len(filtered_df)
total_casualties = filtered_df['Number_of_Casualties'].sum()
avg_severity = filtered_df['Severity'].mode()[0]
avg_speed = filtered_df['Actual_Speed'].mean()

col1.metric("Total Accidents", total_accidents)
col2.metric("Total Casualties", total_casualties)
col3.metric("Most Common Severity", avg_severity)
col4.metric("Avg Speed (km/h)", f"{avg_speed:.2f}")

# Visualizations

# Row 1: Map and Severity
st.subheader("📍 Accident Locations & Severity Distribution")
row1_col1, row1_col2 = st.columns([2, 1])

with row1_col1:
    fig_map = px.scatter_mapbox(filtered_df, lat="Latitude", lon="Longitude", color="Severity",
                                size="Number_of_Casualties", hover_name="City",
                                zoom=3, mapbox_style="open-street-map",
                                title="Accident Hotspots")
    st.plotly_chart(fig_map, use_container_width=True)

with row1_col2:
    severity_counts = filtered_df['Severity'].value_counts()
    fig_pie = px.pie(severity_counts, values=severity_counts.values, names=severity_counts.index,
                     title="Accident Severity Distribution")
    st.plotly_chart(fig_pie, use_container_width=True)

# Row 2: Weather and Time Line
st.subheader("⛈️ Weather Impact & Trends over Time")
row2_col1, row2_col2 = st.columns(2)

with row2_col1:
    weather_counts = filtered_df['Weather_Condition'].value_counts()
    fig_bar = px.bar(weather_counts, x=weather_counts.index, y=weather_counts.values,
                     labels={'x': 'Weather Condition', 'y': 'Number of Accidents'},
                     title="Accidents by Weather Condition", color=weather_counts.index)
    st.plotly_chart(fig_bar, use_container_width=True)

with row2_col2:
    # Group by Month
    filtered_df['Month'] = filtered_df['Date'].dt.month_name()
    monthly_accidents = filtered_df['Month'].value_counts().reindex([
        'January', 'February', 'March', 'April', 'May', 'June', 
        'July', 'August', 'September', 'October', 'November', 'December'
    ])
    fig_line = px.line(x=monthly_accidents.index, y=monthly_accidents.values, markers=True,
                       labels={'x': 'Month', 'y': 'Number of Accidents'},
                       title="Accident Trend over the Year")
    st.plotly_chart(fig_line, use_container_width=True)

# Row 3: Correlation & Speed Analysis
st.subheader("🚦 Speed Analysis & Contributing Factors")
row3_col1, row3_col2 = st.columns(2)

with row3_col1:
    fig_hist = px.histogram(filtered_df, x="Actual_Speed", nbins=20, 
                            title="Speed Distribution at Accident Time", color="Severity")
    st.plotly_chart(fig_hist, use_container_width=True)

with row3_col2:
    vehicle_counts = filtered_df['Vehicle_Type'].value_counts()
    fig_vehicle = px.bar(vehicle_counts, x=vehicle_counts.index, y=vehicle_counts.values,
                         labels={'x': 'Vehicle Type', 'y': 'Count'},
                         title="Accidents by Vehicle Type", color=vehicle_counts.index)
    st.plotly_chart(fig_vehicle, use_container_width=True)

st.markdown("---")
st.markdown("Developed for Road Accident Analysis Project")
