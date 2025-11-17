import pandas as pd

def load_data(path):
    return pd.read_csv(path, parse_dates=['Visit_Date'])


def save_df(df, path):
    df.to_csv(path, index=False)
