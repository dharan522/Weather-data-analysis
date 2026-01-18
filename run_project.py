from src.data_loader import load_weather_data
from src.preprocessing import clean_data
from src.trend_analysis import plot_temperature_trend
from src.forecasting import forecast_temperature

df = load_weather_data("data/weather_data.csv")
df = clean_data(df)
plot_temperature_trend(df)
forecast_temperature(df)

