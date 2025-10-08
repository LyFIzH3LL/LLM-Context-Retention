import pandas as pd
import os
from src.utils.logger import log

def fetch_school_data():
    log("Starting school data fetch...")

    schools = [
        {"name": "Sunrise High School", "address": "Dhaka, Bangladesh", "phone": "0111111111", "source": "mock_ingestion", "record_version": "v1.0"},
        {"name": "Green Valley Academy", "address": "Chattogram, Bangladesh", "phone": "0222222222", "source": "mock_ingestion", "record_version": "v1.0"},
        {"name": "City Central School", "address": "Khulna, Bangladesh", "phone": "0333333333", "source": "mock_ingestion", "record_version": "v1.0"},
    ]

    os.makedirs("data/raw", exist_ok=True)
    df = pd.DataFrame(schools)
    df.to_csv("data/raw/schools.csv", index=False)
    log("✅ Saved school data to data/raw/schools.csv")
    return df

if __name__ == "__main__":
    fetch_school_data()

