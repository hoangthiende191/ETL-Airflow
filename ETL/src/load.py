import os
import pandas as pd
from sqlalchemy import create_engine
from config import DATABASE_URL

def load(df: pd.DataFrame):
    engine = create_engine(DATABASE_URL)
    df.to_sql("Pokemon", engine, schema= None, if_exists= "append", index=False)
