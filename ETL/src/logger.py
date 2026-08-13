import logging 
import os

os.makedirs("logs", exist_ok= True)
logging.basicConfig(
    filename= "logs/pipeline.log",
    level= logging.INFO, 
    format= "%(asctime)s -%(name)s - %(levelname)s - %(message)s",
    force = True)
logger = logging.getLogger(__name__)