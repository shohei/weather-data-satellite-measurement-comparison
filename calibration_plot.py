import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Load the merged data
df = pd.read_csv('weather_comparison_merged.csv')
df['date'] = pd.to_datetime(df['date'])

# --- Calibration Logic ---

def calibrate_linear(sensor_col, sat_col):
    # Filter out NaNs
    valid = df[[sensor_col, sat_col]].dropna()
    X = valid[[sat_col]].values
    y = valid[sensor_col].values
    model = LinearRegression()
    model.fit(X, y)
    a = model.coef_[0]
    b = model.intercept_
    return a, b

# Precipitation Calibration: Simple Scaling Factor (to avoid negative rainfall)
# Factor = Total Sensor / Total Satellite
pcp_factor = df['sensor_pcp'].sum() / df['sat_pcp'].sum()
df['cal_sat_pcp'] = df['sat_pcp'] * pcp_factor

# Temperature Calibration: Linear Regression
t_a, t_b = calibrate_linear('sensor_tavg', 'sat_tavg')
df['cal_sat_tavg'] = df['sat_tavg'] * t_a + t_b

# Solar Radiation Calibration: Linear Regression
s_a, s_b = calibrate_linear('sensor_solrad', 'sat_solrad')
df['cal_sat_solrad'] = df['sat_solrad'] * s_a + s_b

# --- Save Results ---
df.to_csv('weather_calibrated_satellite.csv', index=False)

# --- Plotting ---
fig, axes = plt.subplots(3, 1, figsize=(12, 18), sharex=True)

# 1. Precipitation Plot
axes[0].plot(df['date'], df['sensor_pcp'], label='Experimental (Sensor)', color='blue', alpha=0.6)
axes[0].plot(df['date'], df['sat_pcp'], label='Original Satellite (CHIRPS)', color='red', linestyle=':', alpha=0.5)
axes[0].plot(df['date'], df['cal_sat_pcp'], label='Calibrated Satellite', color='darkred', linewidth=1.5)
axes[0].set_ylabel('Precipitation (mm/day)')
axes[0].set_title('Precipitation Calibration (Scaling Factor: {:.3f})'.format(pcp_factor))
axes[0].legend()
axes[0].grid(True, alpha=0.3)

# 2. Temperature Plot
axes[1].plot(df['date'], df['sensor_tavg'], label='Experimental (Sensor)', color='green', alpha=0.6)
axes[1].plot(df['date'], df['sat_tavg'], label='Original Satellite (ERA5-Land)', color='orange', linestyle=':', alpha=0.5)
axes[1].plot(df['date'], df['cal_sat_tavg'], label='Calibrated Satellite', color='darkgreen', linewidth=1.5)
axes[1].set_ylabel('Avg Temperature (°C)')
axes[1].set_title('Temperature Calibration (y = {:.3f}x + {:.3f})'.format(t_a, t_b))
axes[1].legend()
axes[1].grid(True, alpha=0.3)

# 3. Solar Radiation Plot
axes[2].plot(df['date'], df['sensor_solrad'], label='Experimental (Sensor)', color='purple', alpha=0.6)
axes[2].plot(df['date'], df['sat_solrad'], label='Original Satellite (ERA5-Land)', color='brown', linestyle=':', alpha=0.5)
axes[2].plot(df['date'], df['cal_sat_solrad'], label='Calibrated Satellite', color='indigo', linewidth=1.5)
axes[2].set_ylabel('Solar Radiation (MJ/m²)')
axes[2].set_title('Solar Radiation Calibration (y = {:.3f}x + {:.3f})'.format(s_a, s_b))
axes[2].set_xlabel('Date')
axes[2].legend()
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('weather_calibrated_plots.png')

print("Calibration Parameters:")
print(f"Precipitation Scaling Factor: {pcp_factor:.4f}")
print(f"Temperature: y = {t_a:.4f}x + {t_b:.4f}")
print(f"Solar Radiation: y = {s_a:.4f}x + {s_b:.4f}")
plt.show()