import requests
from datetime import datetime, timedelta
import pandas as pd 
import matplotlib.pyplot as plt
import os

# Calculate dates
today = datetime.now()
week_ago = today - timedelta(days=7)

# Format dates
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

# Correct API URL
url = f"https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min&timezone=auto"

# Request
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print(data)
else:
    print("Error:", response.status_code)

#____________________________________________#

daily_data = data['daily']

# Create DataFrame
df = pd.DataFrame({
    'date': daily_data['time'],
    'max_temp': daily_data['temperature_2m_max'],
    'min_temp': daily_data['temperature_2m_min']
})

# Convert date column
df['date'] = pd.to_datetime(df['date'])

print(df)    

#_________________________________#

plt.figure(figsize=(10, 6))

plt.plot(df['date'], df['max_temp'], marker='o', label='Max Temp')
plt.plot(df['date'], df['min_temp'], marker='o', label='Min Temp')

# Labels and title
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Paris Weather - Past 7 Days')

# Legend
plt.legend()

# Rotate x-axis
plt.xticks(rotation=45)

plt.tight_layout()

# Save plot
plt.savefig('weather_chart.png')

# Show plot
plt.show()

#________________________________#

if not os.path.exists('data'):
    os.makedirs('data')

df.to_csv('data/paris_weather.csv', index=False)
print("Data saved to data/paris_weather.csv")    