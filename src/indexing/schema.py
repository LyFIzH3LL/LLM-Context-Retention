# src/indexing/schema.py

"""
Define a unified Civic Schema for multi-domain data.
Currently focused on clinics; extendable to schools, procurement, etc.
"""

CIVIC_FIELDS = [
    "name",          # Name of entity (clinic, school, etc.)
    "address",       # Full address
    "phone",         # Contact phone
    "source",        # Source of data
    "record_version" # Version of the record
]

def validate_record(record: dict):
    """Ensure record has all required fields; fill missing with default."""
    for field in CIVIC_FIELDS:
        if field not in record or record[field] is None:
            record[field] = "N/A"
    return record
