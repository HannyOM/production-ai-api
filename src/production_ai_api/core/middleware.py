import time 
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware


class MetricsMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.perf_counter()
        response = await call_next(request)
        time_taken_secs = time.perf_counter() - start_time
        request.app.state.time_taken = float(time_taken_secs)
        return response