from fastapi import FastAPI
from memory import store_interaction, get_history

app = FastAPI()

memory = []

@app.post("/store")
def store(data: dict):
    return store_interaction(
        memory,
        data.get("question"),
        data.get("answer"),
        data.get("score", 0)
    )

@app.get("/history")
def history(limit: int = 10):
    return {"history": get_history(memory, limit)}
