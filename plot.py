import pandas as pd
import matplotlib.pyplot as plt

# 1. データの読み込み
df_sat = pd.read_csv('Githioro_Weather_Data_Final_Join.csv')
df_sat['date'] = pd.to_datetime(df_sat['date']).dt.date

# df_sensor = pd.read_csv('24-25Weather_Mawingu.xlsx - Nyandarua.csv')
df_sensor = pd.read_csv('24-25Weather_Mawingu_Nyandarua.csv')
df_sensor['Date'] = pd.to_datetime(df_sensor['Date'], errors='coerce')
df_sensor = df_sensor.dropna(subset=['Date'])

# 2. センサデータの1日単位集計
df_sensor_daily = df_sensor.groupby(df_sensor['Date'].dt.date).agg({
    'Rainfall': 'sum',
    '℃': 'mean',
    'MJ/m2': 'sum'
}).reset_index()
df_sensor_daily.columns = ['date', 'sensor_pcp', 'sensor_tavg', 'sensor_solrad']

# 3. データの結合
df_merged = pd.merge(df_sensor_daily, df_sat, on='date', how='inner').sort_values('date')
df_merged.to_csv('weather_comparison_merged.csv', index=False)

# 4. 可視化 (3枚のグラフ)
fig, axes = plt.subplots(3, 1, figsize=(12, 15), sharex=True)

# 降水量
axes[0].plot(df_merged['date'], df_merged['sensor_pcp'], label='Sensor (Mawingu)', color='blue')
axes[0].plot(df_merged['date'], df_merged['sat_pcp'], label='Satellite (CHIRPS)', color='red', linestyle='--')
axes[0].set_ylabel('Precipitation (mm/day)')
axes[0].set_title('Precipitation Comparison')
axes[0].legend()

# 気温
axes[1].plot(df_merged['date'], df_merged['sensor_tavg'], label='Sensor (Mawingu)', color='green')
axes[1].plot(df_merged['date'], df_merged['sat_tavg'], label='Satellite (ERA5-Land)', color='orange', linestyle='--')
axes[1].set_ylabel('Avg Temperature (°C)')
axes[1].set_title('Temperature Comparison')
axes[1].legend()

# 日射量
axes[2].plot(df_merged['date'], df_merged['sensor_solrad'], label='Sensor (Mawingu)', color='purple')
axes[2].plot(df_merged['date'], df_merged['sat_solrad'], label='Satellite (ERA5-Land)', color='brown', linestyle='--')
axes[2].set_ylabel('Solar Radiation (MJ/m²)')
axes[2].set_title('Solar Radiation Comparison')
axes[2].legend()

plt.tight_layout()
plt.savefig('weather_comparison_plots.png')
plt.show()