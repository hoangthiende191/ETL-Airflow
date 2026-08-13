from datetime import datetime,date
import pandas as pd

def transform(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates()
    df = df.dropna()
    #Change type 
    return df