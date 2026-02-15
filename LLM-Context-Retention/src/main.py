from src.ingestion.fetch_sources import fetch_clinic_data
from src.processing.clean_data import clean_clinic_data
from src.indexing.build_index import build_clinic_index   # <-- must be exact
from src.retrieval.query_index import query_clinic_index
from src.utils.logger import log


if __name__ == "__main__":
    log("🚀 Civic Copilot starting...")

    # --- Step 1: Data Ingestion ---
    df_raw = fetch_clinic_data()

    # --- Step 2: Data Cleaning ---
    df_clean = clean_clinic_data()

    build_clinic_index()

    # --- Test query ---
    results = query_clinic_index("Dhaka Clinic")
    for r in results:
        log(f"Result: {r['name']} | {r['address']} | {r['phone']}")

    log("🎯 Pipeline completed successfully!")

