from src.extract import extract
from src.load import load 
from src.transform import transform
from src.logger import logger

def pipeline():
    logger.info("Extracting")
    df = extract(20,40);

    logger.info("Transforming")
    df = transform(df)
    df.to_csv("Pokemon.csv", index= False)

    logger.info("Loading")
    load(df)
    print("ETL finished")
if __name__ == "__main__":
    pipeline()
