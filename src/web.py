import logging

from fastapi import FastAPI

from src.admin.routes import router as admin_router
from src.auth.routes import router as auth_router
from src.base_routes import router as base_router
from src.client.routes import router as client_router

logging.basicConfig(level=logging.INFO)

app = FastAPI()

app.include_router(base_router)
app.include_router(auth_router)
app.include_router(client_router)
app.include_router(admin_router)
