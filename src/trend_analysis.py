import matplotlib.pyplot as plt
import os

def plot_temperature_trend(df):
    os.makedirs("outputs", exist_ok=True)

    plt.figure()
    plt.plot(df.index, df['temperature'])
    plt.title("Daily Temperature Trend")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.savefig("outputs/temperature_trends.png")
    plt.close()
