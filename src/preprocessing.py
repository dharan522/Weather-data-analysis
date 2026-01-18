def clean_data(df):
    df = df.dropna()
    df = df.asfreq('D')
    df['temperature'] = df['temperature'].interpolate()
    return df
