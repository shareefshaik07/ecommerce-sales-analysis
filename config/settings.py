from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_FILE_PATH = BASE_DIR/"data"/"raw"/"data.csv"

PROCESSED_FILE_PATH = BASE_DIR/"data"/"processed"/"cleaned.csv"
