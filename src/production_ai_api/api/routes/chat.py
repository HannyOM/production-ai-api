import ollama 
from fastapi import APIRouter


chat_router = APIRouter(prefix = "/chat")       


@chat_router.post("")
def conversation():
    response = ollama.chat(
        model = "llama3.2",
        messages = [{
            "role": "user", 
            "content" : "What is the capital of Northern Irelandw?" 
        }]
    )
    return response