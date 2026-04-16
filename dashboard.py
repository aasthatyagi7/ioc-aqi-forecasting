import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="IOC AQI System", layout="wide")
st.title("🏭 IOC Mathura Refinery - AQI Dashboard")

# Load data
df = pd.read_csv("data/gold/feature_table.csv", index_col=0, parse_dates=True)

# Sidebar
alert = st.sidebar.radio("Alert Level", ["NORMAL", "WATCH", "ADVISORY", "ACTION"])
st.sidebar.write("Current AQI:", int(df['us_aqi'].iloc[-1]))

# Main
col1, col2 = st.columns(2)

with col1:
    st.subheader("AQI Trend (Last 7 Days)")
    fig, ax = plt.subplots(figsize=(10,4))
    df['us_aqi'].tail(168).plot(ax=ax, color='blue')
    ax.set_ylabel("US AQI")
    st.pyplot(fig)

with col2:
    st.subheader(f"Status: {alert}")
    if alert == "ACTION":
        st.error("🔴 Stop operations immediately!")
    elif alert == "WATCH":
        st.warning("🟡 Monitor closely")
    else:
        st.success("✅ Normal operations")
        
    st.write("Forecast peak:", int(df['us_aqi'].tail(24).max()))

st.balloons()
