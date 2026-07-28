from fastapi import FastAPI

from app.routes import router as api_router
from app.health import router as health_router
from app.exceptions import global_exception_handler

from slowapi.errors import RateLimitExceeded
from slowapi import _rate_limit_exceeded_handler

from app.limiter import limiter
from app.middleware import LoggingMiddleware

app = FastAPI(

    title="Production AI Agent",

    description="AI Agent using FastAPI + Groq",

    version="1.0.0"

)

app.state.limiter = limiter

app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
)

app.add_middleware(
    LoggingMiddleware
)

app.include_router(api_router)

app.include_router(health_router)

app.add_exception_handler(
    Exception,
    global_exception_handler
)
