import httpx
import ollama 
from fastapi import APIRouter, HTTPException, status


chat_router = APIRouter(prefix = "/chat")   


@chat_router.post("")
def conversation():
    try:
        response = ollama.chat(
            model = "llama3.2",
            messages = [{
                "role": "user", 
                "content" : "What is the capital of Northern Ireland?" 
            }], 
            keep_alive="60m"
        )
        return response
    except (ConnectionError, httpx.ConnectError):
        raise HTTPException(
            status_code = status.HTTP_503_SERVICE_UNAVAILABLE,
            detail = "Ollama service is unreachable bro. Confirm it is running asap."
        )
    except ollama.ResponseError as e:
        raise HTTPException(
            status_code = status.HTTP_502_BAD_GATEWAY,
            detail = f"Bro, the Ollama error is {e.error}"
        )