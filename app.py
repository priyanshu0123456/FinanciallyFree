import pandas as pd
import streamlit as st
import plotly.express as px
import numpy as np


st.set_page_config(layout="wide", page_title="Vehicle Registration Dashboard")


@st.cache_data
def generate_data():
    np.random.seed(42) 
    dates = pd.date_range(start='2022-01-01', end='2024-12-31', freq='MS')
    
    data = []
    vehicle_categories = ['2W', '3W', '4W']
    
    manufacturers = {
        '2W': ['Hero MotoCorp', 'TVS Motor', 'Honda', 'Bajaj'],
        '3W': ['Bajaj Auto', 'Mahindra', 'Piaggio'],
        '4W': ['Maruti Suzuki', 'Hyundai', 'Tata Motors', 'Mahindra'],
    }

    vehicle_classes = {
        '2W': ['M-CYCLE/SCOOTER', 'MOPED', 'MOTOR CYCLE/SCOOTER-USED FOR HIRE'],
        '3W': ['E-RICKSHAW(P)', 'THREE WHEELER (PASSENGER)'],
        '4W': ['MOTOR CAR', 'OMNI BUS', 'PRIVATE SERVICE VEHICLE'],
    }

    for date in dates:
        for category in vehicle_categories:
            for manufacturer in manufacturers[category]:
                for vehicle_class in vehicle_classes[category]:
                    registrations = np.random.randint(1000, 50000)
                    data.append([date, category, manufacturer, vehicle_class, registrations])
    
    df = pd.DataFrame(data, columns=['Date', 'Vehicle Category', 'Manufacturer', 'Vehicle Class', 'Registrations'])
    
    df['Year'] = df['Date'].dt.year
    df['Quarter'] = df['Date'].dt.quarter
    
    return df


df = generate_data()


st.title("🇮🇳 Vahan Dashboard: An Investor's View")
st.markdown("A simple interactive dashboard to analyze vehicle registration trends.")


st.sidebar.header("Dashboard Filters")

# Date range selection
year_options = sorted(df['Year'].unique())
selected_years = st.sidebar.slider("Select Year Range", min_value=min(year_options), max_value=max(year_options), value=(min(year_options), max(year_options)))
filtered_df = df[(df['Year'] >= selected_years[0]) & (df['Year'] <= selected_years[1])]

# Vehicle Category filter
vehicle_category_options = ['All'] + list(filtered_df['Vehicle Category'].unique())
selected_category = st.sidebar.selectbox("Select Vehicle Category", vehicle_category_options)
if selected_category != 'All':
    filtered_df = filtered_df[filtered_df['Vehicle Category'] == selected_category]

# Manufacturer filter
manufacturer_options = ['All'] + list(filtered_df['Manufacturer'].unique())
selected_manufacturer = st.sidebar.selectbox("Select Manufacturer", manufacturer_options)
if selected_manufacturer != 'All':
    filtered_df = filtered_df[filtered_df['Manufacturer'] == selected_manufacturer]


if filtered_df.empty:
    st.warning("No data available for the selected filters.")
else:
   
    st.header("📈 Key Performance Indicators")
    
    yoy_data = filtered_df.groupby('Year')['Registrations'].sum().reset_index()
    yoy_data['YoY Growth (%)'] = yoy_data['Registrations'].pct_change() * 100
    
    qoq_data = filtered_df.groupby(['Year', 'Quarter'])['Registrations'].sum().reset_index()
    qoq_data['QoQ Growth (%)'] = qoq_data['Registrations'].pct_change() * 100
    
    # Display latest YoY and QoQ
    last_year_growth = yoy_data.iloc[-1]['YoY Growth (%)']
    last_quarter_growth = qoq_data.iloc[-1]['QoQ Growth (%)']

    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(label="Total Registrations", value=f"{filtered_df['Registrations'].sum():,}")
        
    with col2:
        if pd.notna(last_year_growth):
            st.metric(label="Year-over-Year Growth (YoY)", value=f"{last_year_growth:.2f}%", delta=f"{last_year_growth:.2f}%")
        else:
            st.metric(label="Year-over-Year Growth (YoY)", value="N/A")
            
    with col3:
        if pd.notna(last_quarter_growth):
            st.metric(label="Quarter-over-Quarter Growth (QoQ)", value=f"{last_quarter_growth:.2f}%", delta=f"{last_quarter_growth:.2f}%")
        else:
            st.metric(label="Quarter-over-Quarter Growth (QoQ)", value="N/A")

    st.header("📊 Registration Trends Over Time")
    
    # Total Registrations Trend
    monthly_data = filtered_df.groupby(filtered_df['Date'].dt.to_period('M'))['Registrations'].sum().reset_index()
    monthly_data['Date'] = monthly_data['Date'].astype(str)
    
    fig_trend = px.line(monthly_data, x='Date', y='Registrations', title='Total Monthly Registrations')
    st.plotly_chart(fig_trend, use_container_width=True)
    
    # Manufacturer-wise breakdown
    if selected_manufacturer == 'All':
        st.subheader("Registrations by Manufacturer")
        manufacturer_data = filtered_df.groupby(['Year', 'Manufacturer'])['Registrations'].sum().reset_index()
        fig_manufacturer = px.bar(manufacturer_data, x='Year', y='Registrations', color='Manufacturer', barmode='group', title='Registrations by Manufacturer Over Time')
        st.plotly_chart(fig_manufacturer, use_container_width=True)
    
    # Vehicle Class breakdown
    st.subheader("Registrations by Vehicle Class")
    class_data = filtered_df.groupby('Vehicle Class')['Registrations'].sum().reset_index().sort_values(by='Registrations', ascending=False)
    fig_class = px.pie(class_data, values='Registrations', names='Vehicle Class', title='Share of Registrations by Vehicle Class')
    st.plotly_chart(fig_class, use_container_width=True)