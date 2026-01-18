from statsmodels.tsa.arima.model import ARIMA
import matplotlib.pyplot as plt
import os

def forecast_temperature(df, steps=30):
    os.makedirs("outputs", exist_ok=True)

    model = ARIMA(df['temperature'], order=(5,1,0))
    model_fit = model.fit()
    forecast = model_fit.forecast(steps=steps)

    plt.figure()
    plt.plot(df.index, df['temperature'], label="Historical")
    plt.plot(forecast.index, forecast, label="Forecast")
    plt.legend()
    plt.title("Temperature Forecast")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.savefig("outputs/forecast_plot.png")
    plt.close()
