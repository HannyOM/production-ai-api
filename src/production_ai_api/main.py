import uvicorn
from fastapi import FastAPI
from production_ai_api.api.routes.health import health_router
from production_ai_api.api.routes.chat import chat_router


app = FastAPI(title="Production AI API")
app.include_router(health_router)
app.include_router(chat_router, prefix = "/v1")


def main() -> None:
    uvicorn.run("production_ai_api.main:app", host="127.0.0.1", port=8000, reload=True)