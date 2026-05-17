import os
from dotenv import load_dotenv
from mem0 import Memory

load_dotenv()

def mem0_memory():
    ### Duplicate function to be integrated into app.py
    # Configuration
    config = {
        "vector_store": {
            "provider": "chroma",
            "config": {"collection_name": "tech_demo", "path": "db"}
        },
        "llm": {
            "provider": "openai",
            "config": {"model": "gpt-4o-mini"}
        }
    }


    # Initiate memory
    memory = Memory.from_config(config)
    return memory

def observability():
    ### This function is to show the example in isolated way - to show how it works
    # Configuration
    config = {
        "vector_store": {
            "provider": "chroma",
            "config": {"collection_name": "tech_demo", "path": "db"}
        },
        "llm": {
            "provider": "openai",
            "config": {"model": "gpt-4o-mini"}
        }
    }


    # Initiate memory
    memory = Memory.from_config(config)
    
    user_id = "user_123"
    # Add data and capture ID
    print("\n---[Step 2] Storing Initial Preference ---")
    result = memory.add("I prefer using FastAPI and AWS.", user_id=user_id)

    # Robust ID extraction
    mem_id = None
    if isinstance(result, list) and len(result) > 0:
        mem_id = result[0].get("id")
    elif isinstance(result, dict):
        # Check both possible locations for IDs
        res_list = result.get("results") or result.get("memories") or []
        if res_list:
            mem_id = res_list[0].get("id")

    # Update data
    print("---[Step 3] Updating Preference (Triggering Change) ---")
    memory.add("Actually, I have decided to move my projects to Google Cloud.", user_id=user_id)

    # Observability: The History Report
    print("\n--- Observability report: Memory Evaluation ---")
    if mem_id:
        history = memory.history(memory_id=mem_id)
        for entry in history:
            print(f"Event: {entry.get('event')}")
            old = entry.get('old_memory') or entry.get('old_value') or 'initial'
            new = entry.get('memory') or entry.get('new_value')
            print(f"old: {old}")
            print(f"New: {new}")
            print("-" * 30)

    else:
        print("Note: Fact already exists or ID not captured. Check 'db' folder.")


    # Final state: Search using the new FILTERS syntax
    print("---\n Final status check ---")
    # Fix: user_id must be in filters = {}
    search_results = memory.search(
        "What is my deployment preference?",
        filters = {"user_id": user_id}
    )

    # Handles search results (list vs dict)
    memories = search_results.get('results') if isinstance(search_results, dict) else search_results

    if memories:
        for res in memories:
            val = res.get('memory') or res.get('payload', {}).get('value')
            print(f"Observed memory: {val} (Score: {res.get('score')})")

    else:
        print("No memories found for this user.")