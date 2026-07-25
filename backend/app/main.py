from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.api.health import router as health_router
from app.api.products import router as products_router
from app.api.users import router as users_router
from app.core.config import settings
from app.database.init_db import create_tables
from app.api.inventory import router as inventory_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    description=settings.DESCRIPTION,
    version=settings.VERSION,
)


@app.on_event("startup")
def startup() -> None:
    """
    Create database tables when the application starts.
    """
    create_tables()


# ==========================================
# Register API Routers
# ==========================================

app.include_router(health_router)
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(products_router)
app.include_router(inventory_router)


# ==========================================
# Home Endpoint
# ==========================================

@app.get("/", tags=["Home"])
def home():
    return {
        "project": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "status": "Running",
        "message": "Welcome to RetailSense AI",
    }