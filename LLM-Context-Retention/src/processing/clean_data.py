# src/processing/clean_data.py

import os
import pandas as pd
from src.utils.logger import log
from src.processing.validate_data import validate_clinic_data, validate_school_data, validate_procurement_data

def clean_clinic_data():
    log("🧹 Cleaning clinic data...")
    raw_path = "data/raw/clinics.csv"
    processed_path = "data/processed/clinics_clean.csv"

    df = pd.read_csv(raw_path)
    df = df.fillna("")
    df["name"] = df["name"].str.strip().str.title()
    df["address"] = df["address"].str.strip()
    df["phone"] = df["phone"].astype(str).str.replace(r"[^0-9+]", "", regex=True)
    df.loc[df["phone"] == "", "phone"] = "N/A"

    df = df.drop_duplicates(subset=["name", "address"])
    df["source"] = "mock_ingestion"
    df["record_version"] = "v1.0"
    df = validate_clinic_data(df)

    os.makedirs("data/processed", exist_ok=True)
    df.to_csv(processed_path, index=False)
    log(f"✅ Clinic data saved to {processed_path}")
    return df

def clean_school_data():
    log("🧹 Cleaning school data...")
    raw_path = "data/raw/schools.csv"
    processed_path = "data/processed/schools_clean.csv"

    df = pd.read_csv(raw_path)
    df = df.fillna("")
    df["name"] = df["name"].str.strip().str.title()
    df["address"] = df["address"].str.strip()
    if "phone" not in df.columns:
        df["phone"] = "N/A"
    else:
        df["phone"] = df["phone"].astype(str).str.replace(r"[^0-9+]", "", regex=True)
        df.loc[df["phone"] == "", "phone"] = "N/A"

    df = df.drop_duplicates(subset=["name", "address"])
    df["source"] = "mock_ingestion"
    df["record_version"] = "v1.0"
    df = validate_school_data(df)

    os.makedirs("data/processed", exist_ok=True)
    df.to_csv(processed_path, index=False)
    log(f"✅ School data saved to {processed_path}")
    return df

def clean_procurement_data():
    log("🧹 Cleaning procurement data...")
    raw_path = "data/raw/procurement.csv"
    processed_path = "data/processed/procurement_clean.csv"

    df = pd.read_csv(raw_path)
    df = df.fillna("")
    df["name"] = df["name"].str.strip().str.title()
    df["address"] = df["address"].str.strip()
    if "phone" not in df.columns:
        df["phone"] = "N/A"
    else:
        df["phone"] = df["phone"].astype(str).str.replace(r"[^0-9+]", "", regex=True)
        df.loc[df["phone"] == "", "phone"] = "N/A"

    df = df.drop_duplicates(subset=["name", "address"])
    df["source"] = "mock_ingestion"
    df["record_version"] = "v1.0"
    df = validate_procurement_data(df)

    os.makedirs("data/processed", exist_ok=True)
    df.to_csv(processed_path, index=False)
    log(f"✅ Procurement data saved to {processed_path}")
    return df

if __name__ == "__main__":
    clean_clinic_data()
    clean_school_data()
    clean_procurement_data()




