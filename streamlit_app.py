import streamlit as st
import mysql.connector
import pandas as pd
import requests
from dotenv import load_dotenv
import os

load_dotenv()  # lataa .env-tiedoston

API_KEY = os.getenv("API_KEY")
DB_PASSWORD = os.getenv("DB_PASSWORD")

# --- Kissakuva API ---
st.title("The Cat API")

if st.button("Click for a Random Cat Image"):
    url = "https://api.thecatapi.com/v1/images/search"
    response = requests.get(url)
    data = response.json()
    cat_url = data[0]["url"]
    st.image(cat_url, caption="Random cat from TheCatAPI")

# --- Weather API ---
with mysql.connector.connect(
    host='localhost',
    user='riku',
    password=os.getenv("DB_PASSWORD"),
    database='weather_db'
) as conn:
    df = pd.read_sql(
        'SELECT * FROM weather_data ORDER BY timestamp DESC LIMIT 50',
        conn
    )

st.title('Weather data from Helsinki')
st.dataframe(df)
