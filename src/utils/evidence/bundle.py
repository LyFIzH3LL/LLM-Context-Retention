# src/utils/evidence/bundle.py

import json
import os
from datetime import datetime

def create_evidence_bundle(answer: str, sources: list, filename_prefix="evidence"):
    """
    Create a versioned evidence bundle for an answer.
    answer: the generated answer text
    sources: list of dicts {name, address, phone, source, record_version}
    """
    os.makedirs("data/evidence", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    bundle = {
        "answer": answer,
        "sources": sources,
        "timestamp": timestamp
    }
    filename = f"data/evidence/{filename_prefix}_{timestamp}.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(bundle, f, indent=4, ensure_ascii=False)
    return filename
