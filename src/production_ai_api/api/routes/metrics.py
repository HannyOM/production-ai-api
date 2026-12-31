from fastapi import APIRouter


metrics_router = APIRouter(prefix = "/metrics")


@metrics_router.get("")
def metrics():
    return {"status": "ok"}