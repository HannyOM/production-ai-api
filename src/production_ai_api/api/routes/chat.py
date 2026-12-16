import ollama 
from fastapi import APIRouter


chat_router = APIRouter()


@chat_router.get("/chat")
def conversation():
    response = ollama.chat(
        model = "llama3.2",
        messages = [{
            "role": "user", 
            "content" : "What is the capital of Nigeria?" 
        }]
    )
    return response