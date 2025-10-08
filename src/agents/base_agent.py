from src.utils.logger import log

class CivicAgent:
    def __init__(self, name):
        self.name = name

    def validate_results(self, results):
        """
        Adds confidence score to each result and flags low-confidence results for human review.
        - results: List of dictionaries from the agent's query
        Returns: validated results
        """
        validated = []

        for r in results:
            # Step 1: Assign a confidence score (0.0 to 1.0)
            # Placeholder logic: assign 1.0 by default
            r["confidence"] = 1.0

            # Step 2: Flag low-confidence results for human review
            # You can set threshold, e.g., 0.7
            r["human_review"] = r["confidence"] < 0.7

            validated.append(r)

        # Step 3: Logging summary
        low_conf_count = sum(1 for r in validated if r["human_review"])
        if low_conf_count > 0:
            log(f"[{self.name}] ⚠️ {low_conf_count} low-confidence results flagged for human review.")
        else:
            log(f"[{self.name}] ✅ All results are high-confidence.")

        return validated

    def generate_answer(self, results):
        """
        Converts validated results into a string answer.
        """
        answer_lines = []
        for r in results:
            line = " | ".join(f"{k}: {v}" for k, v in r.items() if k not in ["human_review"])
            answer_lines.append(line)
        return "\n".join(answer_lines)



