from fastapi import FastAPI
from app.modules.user.route import router as user_router
from app.db.base import Base
from app.db.session import engine

from app.core.limiter import limiter

from slowapi.middleware import SlowAPIMiddleware
from slowapi.errors import RateLimitExceeded
from slowapi.extension import _rate_limit_exceeded_handler

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.include_router(user_router, prefix="/users")