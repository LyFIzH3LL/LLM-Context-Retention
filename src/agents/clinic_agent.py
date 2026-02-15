import os
import json

class ClinicAgent:
    def __init__(self, records):
        self.records = records
        self.domain = "clinic"

    def get_all_records(self):
        return self.records

    def answer_with_evidence(self, query_text, top_k=3):
        query_lower = query_text.lower().strip()

        # If query is exactly "clinic", return all records
        if query_lower == "clinic":
            results = self.get_all_records()
        else:
            query_words = query_lower.split()
            results = []
            for rec in self.records:
                rec_text = f"{rec['name']} {rec['address']}".lower()
                if any(word in rec_text for word in query_words):
                    results.append(rec)

        evidence_file = f"data/evidence/{self.domain}_{query_text.replace(' ', '_')}.json"
        os.makedirs(os.path.dirname(evidence_file), exist_ok=True)
        with open(evidence_file, "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=2)

        return results, [evidence_file]








