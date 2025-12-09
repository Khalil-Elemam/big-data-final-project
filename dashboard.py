import streamlit as st
import pandas as pd
import os
from minio import Minio
import io
import matplotlib.pyplot as plt
import seaborn as sns
from dotenv import load_dotenv

# Load Config
load_dotenv()
MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "localhost:9002")
MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY", "minioadmin")
MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY", "minioadmin")
BUCKET_SILVER = os.getenv("MINIO_BUCKET_SILVER", "silver")
BUCKET_GOLD = os.getenv("MINIO_BUCKET_GOLD", "gold")

st.set_page_config(page_title="Traffic & Weather Analytics", layout="wide")

@st.cache_resource
def get_minio_client():
    return Minio(
        MINIO_ENDPOINT,
        access_key=MINIO_ACCESS_KEY,
        secret_key=MINIO_SECRET_KEY,
        secure=False
    )

client = get_minio_client()

def load_data(bucket, filename, file_type='csv'):
    try:
        obj = client.get_object(bucket, filename)
        data = obj.read()
        if file_type == 'csv':
            return pd.read_csv(io.BytesIO(data))
        elif file_type == 'parquet':
            return pd.read_parquet(io.BytesIO(data))
    except Exception as e:
        st.error(f"Error loading {filename} from {bucket}: {e}")
        return None

# Title
st.title("🚦 Urban Traffic & Weather Analytics Dashboard")
st.markdown("Analysis of how weather conditions impact traffic patterns in London.")

# Sidebar
st.sidebar.header("Navigation")
options = st.sidebar.radio("Go to:", ["Overview & Stats", "Monte Carlo Simulation", "Factor Analysis"])

if options == "Overview & Stats":
    st.header("cleaned Dataset Statistics (Silver Layer)")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Weather Data")
        df_weather = load_data(BUCKET_SILVER, "weather_clean.parquet", "parquet")
        if df_weather is not None:
            st.metric("Total Records", len(df_weather))
            st.dataframe(df_weather.describe())
            st.write("Sample Data:", df_weather.head())
            
    with col2:
        st.subheader("Traffic Data")
        df_traffic = load_data(BUCKET_SILVER, "traffic_clean.parquet", "parquet")
        if df_traffic is not None:
            st.metric("Total Records", len(df_traffic))
            st.dataframe(df_traffic.describe())
            st.write("Sample Data:", df_traffic.head())

    st.subheader("Aggregated Insights")
    df_agg = load_data(BUCKET_GOLD, "traffic_by_weather.csv", "csv")
    if df_agg is not None:
        st.bar_chart(data=df_agg, x='weather_condition', y=['vehicle_count', 'accident_count'])

elif options == "Monte Carlo Simulation":
    st.header("Monte Carlo Simulation Results")
    st.markdown("Predicted traffic congestion and accident risks under different weather scenarios.")
    
    df_sim = load_data(BUCKET_GOLD, "simulation_results.csv", "csv")
    if df_sim is not None:
        st.dataframe(df_sim.style.highlight_max(axis=0, color='red'))
        
        st.subheader("Risk Visualization")
        fig, ax = plt.subplots()
        sns.barplot(data=df_sim, x='Prob_Traffic_Jam', y='Scenario', ax=ax, palette='OrRd')
        ax.set_title("Probability of Traffic Jam (> Threshold)")
        st.pyplot(fig)

elif options == "Factor Analysis":
    st.header("Factor Analysis Insights")
    st.markdown("Latent factors explaining the relationship between weather and traffic variables.")
    
    df_fa = load_data(BUCKET_GOLD, "factor_loadings.csv", "csv")
    if df_fa is not None:
        # First column is usually the index (feature name) if saved without index=False or loaded weirdly
        if df_fa.columns[0] == "Unnamed: 0":
            df_fa.set_index("Unnamed: 0", inplace=True)
            
        st.write("Factor Loadings:")
        st.dataframe(df_fa.style.background_gradient(cmap="coolwarm"))
        
        st.subheader("Heatmap")
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.heatmap(df_fa, annot=True, cmap="coolwarm", center=0, ax=ax)
        st.pyplot(fig)
