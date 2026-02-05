import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(page_title="Ad Spend Predictor", page_icon="💰", layout="centered")

# Load data
df = pd.read_csv('ad_spend.csv')

# Title
st.title("💰 Ad Spend Predictor")

# Input section
col1, col2 = st.columns(2)

with col1:
    st.write("### 💵 Ad Spend")
    ad_spend = st.number_input("Enter amount", 0, 2000, 500, 10)
    st.write(f"**${ad_spend}**")

with col2:
    st.write("### 🌦️ Season")
    season = st.selectbox("Select season", ["Monsoon", "Winter", "Summer"])
    season_icons = {"Monsoon": "🌧️", "Winter": "❄️", "Summer": "☀️"}
    st.write(f"**{season_icons[season]} {season}**")

# Predict button
st.write("")
if st.button("🎯 Predict", type="primary", use_container_width=True):
    # Find exact match in data
    exact_match = df[(df['Ad Spend ($)'] == ad_spend) & (df['Season'] == season)]
    
    if len(exact_match) > 0:
        revenue = exact_match['Revenue ($)'].values[0]
        st.success(f"### 💰 Predicted Revenue: ${revenue:,.2f}")
    else:
        # Find closest match
        closest = df[(df['Ad Spend ($)'].between(ad_spend-50, ad_spend+50)) & 
                     (df['Season'] == season)]
        if len(closest) > 0:
            avg_revenue = closest['Revenue ($)'].mean()
            st.success(f"### 💰 Predicted Revenue: ${avg_revenue:,.2f}")
        else:
            st.error("No matching data found!")

