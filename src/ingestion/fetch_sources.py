# src/ingestion/fetch_sources.py

import requests
from bs4 import BeautifulSoup
import pandas as pd
import os
from src.utils.logger import log


def fetch_clinic_data():
    log("Starting clinic data fetch...")

    url = "https://example.com/public-clinics"
    clinics = []

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for div in soup.find_all("div", class_="clinic"):
            name = div.find("h3").get_text(strip=True) if div.find("h3") else "Unknown Clinic"
            address = div.find("p", class_="address").get_text(strip=True) if div.find("p", class_="address") else "Unknown Address"
            phone = div.find("p", class_="phone").get_text(strip=True) if div.find("p", class_="phone") else "N/A"
            clinics.append({"name": name, "address": address, "phone": phone})

    except Exception as e:
        log(f"❌ Failed to fetch data: {e}")
        log("⚠️ Using fallback clinic data instead.")

    # Fallback always runs if clinics is empty
    if not clinics:
        clinics = [
            {"name": "Green Life Clinic", "address": "Dhaka, Bangladesh", "phone": "01700000000"},
            {"name": "CityCare Medical", "address": "Chattogram, Bangladesh", "phone": "01800000000"},
            {"name": "MediTrust Hospital", "address": "Khulna, Bangladesh", "phone": "01900000000"},
        ]

    # Save data to CSV
    os.makedirs("data/raw", exist_ok=True)
    df = pd.DataFrame(clinics)
    df.to_csv("data/raw/clinics.csv", index=False)
    log("✅ Saved clinic data to data/raw/clinics.csv")

    return df


if __name__ == "__main__":
    fetch_clinic_data()
