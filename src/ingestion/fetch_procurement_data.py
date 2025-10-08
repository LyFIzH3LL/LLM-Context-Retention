import os
import pandas as pd
from src.utils.logger import log

def fetch_procurement_data():
    log("Starting procurement data fetch...")

    items = [
        {"name": "Dhaka Masks Co", "address": "Dhaka, Bangladesh", "phone": "0777777777", "source": "mock_ingestion", "record_version": "v1.0"},
        {"name": "Chattogram Masks Co", "address": "Chattogram, Bangladesh", "phone": "0888888888", "source": "mock_ingestion", "record_version": "v1.0"},
        {"name": "Khulna PPE Supplies", "address": "Khulna, Bangladesh", "phone": "0999999999", "source": "mock_ingestion", "record_version": "v1.0"},
    ]

    project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    raw_folder = os.path.join(project_root, "data", "raw")
    os.makedirs(raw_folder, exist_ok=True)

    csv_path = os.path.join(raw_folder, "procurement.csv")
    df = pd.DataFrame(items)
    df.to_csv(csv_path, index=False)
    log(f"✅ Saved procurement data to {csv_path}")
    return df

if __name__ == "__main__":
    fetch_procurement_data()


