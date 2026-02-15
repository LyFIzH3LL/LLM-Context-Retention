# src/indexing/build_index.py

import os
import pandas as pd
from sentence_transformers import SentenceTransformer
import pickle
from src.indexing.schema import validate_record
from src.utils.logger import log

EMBED_MODEL = "all-MiniLM-L6-v2"  # small & fast embedding model

def build_index(records_csv, index_path, domain_name="Domain"):
    """Generic function to build index from CSV"""
    if not os.path.exists(records_csv):
        log(f"❌ Cleaned {domain_name} data not found.")
        return None

    log(f"📦 Building {domain_name} index...")

    df = pd.read_csv(records_csv)
    records = df.to_dict(orient="records")

    # Validate records
    records = [validate_record(r) for r in records]

    # Build embeddings
    model = SentenceTransformer(EMBED_MODEL)
    texts = [f"{r['name']} {r['address']} {r['phone']}" for r in records]
    embeddings = model.encode(texts, show_progress_bar=True)

    # Save index
    os.makedirs(os.path.dirname(index_path), exist_ok=True)
    with open(index_path, "wb") as f:
        pickle.dump({"records": records, "embeddings": embeddings}, f)

    log(f"✅ {domain_name} index saved to {index_path}")
    return records, embeddings

def build_clinic_index():
    return build_index("data/processed/clinics_clean.csv", "data/index/clinic_index.pkl", "Clinic")

def build_school_index():
    return build_index("data/processed/schools_clean.csv", "data/index/school_index.pkl", "School")

def build_procurement_index():
    return build_index("data/processed/procurement_clean.csv", "data/index/procurement_index.pkl", "Procurement")


if __name__ == "__main__":
    build_clinic_index()
    build_school_index()
    build_procurement_index()

