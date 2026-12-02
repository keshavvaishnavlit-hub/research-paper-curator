from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.config import get_settings
from src.db import models 
from src.db.database import Base, engine
from src.routers import health

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for FastAPI application.

    This function is called when the application starts and stops. It can be used
    to perform any setup or teardown tasks, such as initializing resources or
    cleaning up connections.
    """
    # Perform any startup tasks here (e.g., database migrations, resource initialization)
    Base.metadata.create_all(bind=engine)
    yield
    # Perform any shutdown tasks here (e.g., closing connections, releasing resources)

app = FastAPI(title=get_settings().app_name, lifespan=lifespan)
app.include_router(health.router, prefix="/api/v1", tags=["Health"])