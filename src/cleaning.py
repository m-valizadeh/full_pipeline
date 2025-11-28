def clean(df):
    df.columns = df.columns.str.strip()
    df = df.fillna("")
    return df
