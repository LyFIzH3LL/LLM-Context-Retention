# src/chat/chat_interface.py

from src.agents.multi_agent_controller import MultiAgentController
from src.utils.logger import log

def start_chat():
    # Initialize controller with all agents
    controller = MultiAgentController()

    print("[💬] Civic Copilot Chat started! Type 'exit' to quit.\n")

    while True:
        query = input("Enter your query: ").strip()
        if query.lower() == "exit":
            print("Goodbye!")
            break

        # Determine domain automatically based on keywords
        domain = None
        q_lower = query.lower()
        if "clinic" in q_lower:
            domain = "clinic"
        elif "school" in q_lower:
            domain = "school"
        elif "mask" in q_lower or "procurement" in q_lower:
            domain = "procurement"

        if not domain:
            print("[⚠️] Could not determine domain. Please include 'clinic', 'school', or 'mask'.\n")
            continue

        print(f"[🤖] Querying domain: {domain}")

        # Query the controller
        answers, evidence_files = controller.query(domain=domain, query_text=query)

        # Print results
        if not answers:
            print(f"[⚠️] No results found for query: '{query}'\n")
            continue

        if isinstance(answers, list):
            print(f"[🔎] Top {len(answers)} results for query: '{query}'\n")
            print("=== Combined Answers ===\n")
            for ans in answers:
                if isinstance(ans, dict):
                    print(f"name: {ans.get('name', 'N/A')} | "
                          f"address: {ans.get('address', 'N/A')} | "
                          f"phone: {ans.get('phone', 'N/A')}")
                else:
                    print(ans)
            print()
        else:
            # In case answers are in dict format per domain
            for dom, domain_answers in answers.items():
                print(f"[{dom.upper()}]")
                for ans in domain_answers:
                    print(ans)
                print()

        # Evidence files info
        if evidence_files:
            if isinstance(evidence_files, str):
                evidence_files = [evidence_files]  # Ensure it's a list
            for file in evidence_files:
                print(f"[✅ Evidence bundles saved for query '{query}']\n{file}")
        print()

if __name__ == "__main__":
    start_chat()












