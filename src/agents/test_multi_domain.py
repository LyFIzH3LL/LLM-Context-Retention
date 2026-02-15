from src.agents.multi_agent_controller import MultiAgentController

def main():
    controller = MultiAgentController()
    query_text = "Dhaka Clinic"  # Try: "Dhaka School" or "Masks"

    answers, evidence_files = controller.query(query_text)

    print("\n=== Combined Answers ===")
    for domain, ans in answers.items():
        print(f"\n[{domain.upper()}]")
        print(ans)

    print("\n✅ Evidence bundles saved:")
    for f in evidence_files:
        print(f)

if __name__ == "__main__":
    main()
