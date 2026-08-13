import os
import pandas as pd
import requests
import json
from datetime import datetime
from src.logger import logger
from config import PK_API, RAW_DIR
def extract(limit: int, offset: int):
    params = {
        "limit" : limit,
        "offset" : offset,
    }
    logger.info("Getting API")
    response = requests.get(url = PK_API,params = params)
    data = response.json()
    # print(type(data))
    # print(data.keys())
    df = pd.DataFrame(data["results"])
    logger.info("Read JSON")

    os.makedirs(RAW_DIR, exist_ok=True)
    filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".json"
    with open(RAW_DIR / filename, "w", encoding= "utf-8") as f:
        json.dump(data,f,indent=4)
    return df

