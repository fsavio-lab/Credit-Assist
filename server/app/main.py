from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from .api import router as api_router
from app.db.stores import APP_STORE
from app.middlewares import JWTMiddleware
from app.core import SETTINGS


@asynccontextmanager
async def app_lifespan(app: FastAPI):
    await APP_STORE.connect()
    yield
    await APP_STORE.disconnect()


app = FastAPI(lifespan=app_lifespan)

# Setup Middlewares
app.add_middleware(
    JWTMiddleware,
    # Define routes to be excluded from authentication
    excluded_routes=SETTINGS.EXCLUDED_ROUTES,
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=SETTINGS.ALLOWED_HOSTS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Setup Router
app.include_router(api_router)


# Health Check
@app.get("/health",tags=["Health Check"])
async def health_check():
    return {"status": "ok"}
