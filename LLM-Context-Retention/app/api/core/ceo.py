import json
import ollama
from datetime import datetime

# System prompt defining the "Memory Controller"

SYSTEM_PROMPT = """
You are the Memory Controller (CEO) for an Async-Cognitive Memory Pipeline.
Your task is to analyze user input and return a JSON object with THREE fields:

1. "category": Classify as "Factual" (needs retrieval), "Procedural" (chit-chat), or "New Info" (to be stored).
2. "expanded_query": Convert relative time (e.g., "yesterday") into YYYY-MM-DD based on CURRENT_DATE.
3. "response": 
   - For "Procedural": A helpful, friendly reply.
   - For "New Info": A confirmation that you've recorded the information.
   - For "Factual": Leave this as an empty string (the Hot Path will generate the final answer).

CURRENT_DATE: {current_date}

Return ONLY valid JSON.

"""


def memory_controller_phase(user_input):
    current_date = datetime.now().strftime("%Y-%m-%d")

    # Calling Llama-3-8B via Ollama
    response = ollama.chat(
        model='llama3.2:3b',
        # model='llama3:8b',  #CURRENTLY COMMENTED OUT AS OUUUUUUR GPU CANNOT LOAD THIS MODEL
        format='json',  # Ensuring the output is a VALID JSON object
        messages=[
            {'role': 'system', 'content': SYSTEM_PROMPT.format(
                current_date=current_date)},
            {'role': 'user', 'content': user_input}
        ]
    )

    # Parsing the model's response

    result = json.loads(response['message']['content'])
    category = result.get("category")
    expanded_query = result.get("expanded_query")
    dynamic_reply = result.get("response")

    # Routing Logic

    # Path 1: Procedural -> Immediate Response
    if category == "Procedural":
        return {"status": "success",
                "route": "immediate",
                "response": dynamic_reply}

    # Path 2: Factual -> Trigger HOT PATH
    elif category == "Factual":
        # Logic for Phase 2: Vector Search
        return {"status": "success",
                "route": "hot_path",
                "query": expanded_query}

    # Path 3: New Info -> Trigger COLD PATH
    elif category == "New Info":
        # Logic for Phase 3: Background Janitor
        return {"status": "success",
                "route": "cold_path",
                "message": dynamic_reply}

    return {"status": "error",
            "message": "Invald category returned by CEO."}
