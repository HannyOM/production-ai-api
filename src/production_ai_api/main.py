import uvicorn
from fastapi import FastAPI
from production_ai_api.api.routes.health import health_router
from production_ai_api.api.routes.chat import chat_router
from production_ai_api.api.routes.metrics import metrics_router
from production_ai_api.core.middleware import MetricsMiddleware

app = FastAPI(title="Production AI API")

# Register routes
app.include_router(health_router)
app.include_router(chat_router, prefix = "/v1")
app.include_router(metrics_router, prefix = "/v1")

# Register middleware
app.add_middleware(MetricsMiddleware)


def main() -> None:
    uvicorn.run("production_ai_api.main:app", host="127.0.0.1", port=8000, reload=True)