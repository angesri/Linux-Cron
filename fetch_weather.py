#!/usr/bin/env python3
import requests
import mysql.connector
from datetime import datetime
from zoneinfo import ZoneInfo

from dotenv import load_dotenv
import os

load_dotenv()  # lataa .env-tiedoston

API_KEY = os.getenv("API_KEY")
DB_PASSWORD = os.getenv("DB_PASSWORD")




API_KEY = os.getenv("API_KEY")  
CITY = 'Helsinki'
URL = f'https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric'

conn = mysql.connector.connect(
    host='localhost',
    user='riku',          
    password=os.getenv("DB_PASSWORD"), 
    database='weather_db' 
)

cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS weather_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    city VARCHAR(50),
    temperature FLOAT,
    description VARCHAR(100),
    timestamp DATETIME
)''')

response = requests.get(URL)
data = response.json()
temp = data['main']['temp']
desc = data['weather'][0]['description']
timestamp = datetime.now(ZoneInfo("Europe/Helsinki"))

cursor.execute(
    'INSERT INTO weather_data (city, temperature, description, timestamp) VALUES (%s, %s, %s, %s)',
    (CITY, temp, desc, timestamp)
)

conn.commit()
cursor.close()
conn.close()

print(f'Data tallennettu: {CITY} {temp}C {desc}')
