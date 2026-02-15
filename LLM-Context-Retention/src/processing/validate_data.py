# src/processing/validate_data.py

import pandas as pd
from src.utils.logger import log


def validate_clinic_data(df: pd.DataFrame) -> pd.DataFrame:
    """Validate and auto-correct clinic data."""
    log("🔍 Starting clinic data validation...")

    # --- Fix missing names and addresses ---
    missing_name = df["name"].isna() | (df["name"].str.strip() == "")
    if missing_name.any():
        log(f"⚠️ {missing_name.sum()} missing names found → filling with 'Unknown Clinic'")
        df.loc[missing_name, "name"] = "Unknown Clinic"

    missing_address = df["address"].isna() | (df["address"].str.strip() == "")
    if missing_address.any():
        log(f"⚠️ {missing_address.sum()} missing addresses found → filling with 'Unknown Address'")
        df.loc[missing_address, "address"] = "Unknown Address"

    # --- Normalize phone numbers ---
    df["phone"] = df["phone"].astype(str).str.replace(r"[^0-9+]", "", regex=True)
    invalid_phone = ~df["phone"].str.match(r"^\+?\d{10,15}$")
    if invalid_phone.any():
        log(f"⚠️ {invalid_phone.sum()} invalid phone numbers found → setting to 'N/A'")
        df.loc[invalid_phone, "phone"] = "N/A"

    log("✅ Clinic data validation and auto-correction completed.")
    return df


def validate_school_data(df: pd.DataFrame) -> pd.DataFrame:
    """Validate and auto-correct school data."""
    log("🔍 Starting school data validation...")

    missing_name = df["name"].isna() | (df["name"].str.strip() == "")
    if missing_name.any():
        log(f"⚠️ {missing_name.sum()} missing school names → filling with 'Unknown School'")
        df.loc[missing_name, "name"] = "Unknown School"

    missing_address = df["address"].isna() | (df["address"].str.strip() == "")
    if missing_address.any():
        log(f"⚠️ {missing_address.sum()} missing addresses → filling with 'Unknown Address'")
        df.loc[missing_address, "address"] = "Unknown Address"

    if "seats" in df.columns:
        df["seats"] = pd.to_numeric(df["seats"], errors="coerce").fillna(0).astype(int)

    log("✅ School data validation completed.")
    return df


def validate_procurement_data(df: pd.DataFrame) -> pd.DataFrame:
    """Validate and auto-correct procurement data."""
    log("🔍 Starting procurement data validation...")

    missing_name = df["name"].isna() | (df["name"].str.strip() == "")
    if missing_name.any():
        log(f"⚠️ {missing_name.sum()} missing supplier names → filling with 'Unknown Supplier'")
        df.loc[missing_name, "name"] = "Unknown Supplier"

    missing_address = df["address"].isna() | (df["address"].str.strip() == "")
    if missing_address.any():
        log(f"⚠️ {missing_address.sum()} missing addresses → filling with 'Unknown Address'")
        df.loc[missing_address, "address"] = "Unknown Address"

    if "phone" in df.columns:
        df["phone"] = df["phone"].astype(str).str.replace(r"[^0-9+]", "", regex=True)
        invalid_phone = ~df["phone"].str.match(r"^\+?\d{10,15}$")
        if invalid_phone.any():
            log(f"⚠️ {invalid_phone.sum()} invalid phone numbers → setting to 'N/A'")
            df.loc[invalid_phone, "phone"] = "N/A"

    if "item" in df.columns:
        df["item"] = df["item"].fillna("Unknown Item").str.strip().str.title()

    log("✅ Procurement data validation completed.")
    return df

