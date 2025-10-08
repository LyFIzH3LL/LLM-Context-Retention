# src/agents/test_agent.py

from src.agents.base_agent import CivicAgent
from src.retrieval.query_index import query_clinic_index
from src.utils.evidence.bundle import create_evidence_bundle

def main():
    agent = CivicAgent("ClinicAgent")

    # Step 1: Query clinic index
    results = query_clinic_index("Dhaka Clinic")

    # Step 2: Validate results
    validated = agent.validate_results(results)

    # Step 3: Generate answer
    answer = agent.generate_answer(validated)
    print("=== Answer ===")
    print(answer)

    # Step 4: Create evidence bundle
    evidence_file = create_evidence_bundle(answer, validated)
    print(f"\n✅ Evidence saved to {evidence_file}")

if __name__ == "__main__":
    main()

