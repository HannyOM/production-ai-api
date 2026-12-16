import uvicorn
from fastapi import FastAPI
import ollama 

app = FastAPI(title="Production AI API")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

@app.get("/chat")
def conversation():
    response = ollama.chat(
        model = "llama3.2",
        messages = [{
            "role": "user", 
            "content" : "What is the capital of Nigeria?" 
        }]
    )
    return response

def main() -> None:
    uvicorn.run("production_ai_api.main:app", host="0.0.0.0", port=8000, reload=True)