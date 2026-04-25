import requests
import pandas as pd
from datetime import datetime
from pathlib import Path

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 50.6292,
    "longitude": 3.0573,
    "current": "temperature_2m",
    "timezone": "Europe/Paris"
}

response = requests.get(url, params=params)
data = response.json()

temperature = data["current"]["temperature_2m"]


row = {
    "city": "Lille",
    "temperature": temperature,
    "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
}


df = pd.DataFrame([row])


output_path = Path("data/weather_clean.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("Fichier CSV créé :", output_path)