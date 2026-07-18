from fastapi import FastAPI
from app.routes import router
from app.database import engine
from app.models import Base

from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Nepal Currency Converter API",
    description="Convert USD to NPR using live exchange rates and store conversion history.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
