import requests
import sqlite3
import pandas as pd
from datetime import datetime

url = "https://api.open-meteo.com/v1/forecast?latitude=0.5071&longitude=101.4478&hourly=temperature_2m,precipitation,relative_humidity_2m&timezone=Asia%2FJakarta"
response = requests.get(url)
data = response.json()

df = pd.DataFrame(data['hourly'])
df['city'] = 'Pekanbaru'
df['created_at'] = datetime.now()
print(f"Berhasil ambil {len(df)} baris data cuaca")
print(df.head())

conn = sqlite3.connect('cuaca_pku.db')
df.to_sql('cuaca_harian', conn, if_exists='replace', index=False)
conn.close()
print("Berhasil disimpan ke cuaca_pku.db")