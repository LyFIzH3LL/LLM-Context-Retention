import sys
from app.api.core.ceo import memory_controller_phase
from app.api.core.retrieval import HotPathRetriever
from app.api.core.janitor import ColdPathJanitor
from app.api.core.optimizer import MemoryOptimizer


def chat_loop():
    print("--- Async-Cognitive Memory Pipeline Active ---")
    print("Type 'exit' to quit or 'optimize' to run Phase 4 consolidation.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == 'exit':
            break

        if user_input.lower() == 'optimize':
            print("Optimizer: Scanning for memory clusters...")
            opt = MemoryOptimizer()
            try:
                summary = opt.run_consolidation(batch_size=5)
                print(f"Optimizer Result: {summary}")
            finally:
                opt.close()
            continue

        # --- PHASE 1: THE CEO ---
        # Decides the route and handles date expansion
        decision = memory_controller_phase(user_input)

        category = decision.get("category")
        expanded_date = decision.get(
            "query") if category == "Factual" else decision.get("expanded_query")
        reply = decision.get("response") or decision.get("message")

        # --- ROUTING LOGIC ---

        # PATH 1: Procedural (Chit-chat)
        if decision["route"] == "immediate":
            print(f"AI: {reply}")

        # PATH 2: Factual (The Hot Path)
        elif decision["route"] == "hot_path":
            print(f"[*] Triggering Hot Path for date: {expanded_date}")
            retriever = HotPathRetriever()
            try:
                context = retriever.retrieve(user_input, expanded_date)
                # Here you could pass 'context' to a final Llama-3 call for a polished answer
                print(f"AI (Memory Context): {context}")
            finally:
                retriever.close()

        # PATH 3: New Info (The Cold Path)
        elif decision["route"] == "cold_path":
            print(f"[*] Triggering Cold Path to store memory...")
            janitor = ColdPathJanitor()
            try:
                # We use the expanded_date from the CEO to ensure temporal grounding
                archive_status = janitor.store_memory(
                    user_input, expanded_date)
                print(f"AI: {reply} ({archive_status})")
            finally:
                janitor.close()


if __name__ == "__main__":
    try:
        chat_loop()
    except KeyboardInterrupt:
        print("\nPipeline deactivated. Goodbye!")
        sys.exit(0)
