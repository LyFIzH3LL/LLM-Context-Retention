# src/agents/test_clinic_agent.py

from src.agents.clinic_agent import ClinicAgent

def main():
    agent = ClinicAgent()

    query_text = "Dhaka Clinic"
    answer, evidence_file = agent.answer_with_evidence(query_text)

    print("=== Answer ===")
    print(answer)
    print(f"\n✅ Evidence saved to {evidence_file}")

if __name__ == "__main__":
    main()
