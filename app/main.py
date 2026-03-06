from fastapi import FastAPI
from app.routers import orden_router

app = FastAPI()

app.include_router(orden_router.router)