# src/utils/logger.py

import datetime

def log(message: str):
    """Print log messages with timestamps."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] {message}")
