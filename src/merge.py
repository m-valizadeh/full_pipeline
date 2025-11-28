import pandas as pd
from pathlib import Path

def merge_files(folder):
    files = list(Path(folder).glob("*.xlsx"))
    df_list = [pd.read_excel(f) for f in files]
    return pd.concat(df_list, ignore_index=True)
