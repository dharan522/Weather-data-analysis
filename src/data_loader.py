import pandas as pd

def load_weather_data(filepath):
    df = pd.read_csv(filepath, parse_dates=['date'])
    df.set_index('date', inplace=True)
    return df
