from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from src.infrastructure.sqlite.connection import Base, engine
from src.presentation.fastapi.routes.crm.api import ROUTER

Base.metadata.create_all(bind=engine)
app = FastAPI(
    title="CRM API",
    description="CRM API",
    version="1.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(ROUTER)
