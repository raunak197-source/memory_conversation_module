import uuid
from datetime import datetime

MAX_MEMORY = 100

def store_interaction(memory, question, answer, score):
    if not question or not answer:
        return {"error": "Invalid input"}

    # Prevent duplicate questions
    if any(item["question"] == question for item in memory):
        return {"error": "Duplicate question"}

    entry = {
        "id": str(uuid.uuid4()),
        "question": question,
        "answer": answer,
        "score": score,
        "timestamp": datetime.now().isoformat()
    }

    memory.append(entry)

    # Maintain memory size
    if len(memory) > MAX_MEMORY:
        memory.pop(0)

    return entry

def get_history(memory, limit=10):
    return memory[-limit:]
