import os
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")
DATA_DIR = (BASE_DIR / "data")
RAW_DIR = (DATA_DIR / "raw")

PK_API = os.getenv("POKEMON")
DATABASE_URL = os.getenv("DATABASE_URL")