# src/retrieval/query_index.py

import pickle
import numpy as np
from sentence_transformers import SentenceTransformer
import os
from src.utils.logger import log

EMBED_MODEL = "all-MiniLM-L6-v2"


def load_clinic_index(index_path="data/index/clinic_index.pkl"):
    if not os.path.exists(index_path):
        raise FileNotFoundError(f"Clinic index not found at {index_path}")
    with open(index_path, "rb") as f:
        index_data = pickle.load(f)
    return index_data["records"], index_data["embeddings"]


def load_school_index(index_path="data/index/school_index.pkl"):
    if not os.path.exists(index_path):
        raise FileNotFoundError(f"School index not found at {index_path}")
    with open(index_path, "rb") as f:
        index_data = pickle.load(f)
    return index_data["records"], index_data["embeddings"]


def load_procurement_index(index_path="data/index/procurement_index.pkl"):
    if not os.path.exists(index_path):
        raise FileNotFoundError(f"Procurement index not found at {index_path}")
    with open(index_path, "rb") as f:
        index_data = pickle.load(f)
    return index_data["records"], index_data["embeddings"]


