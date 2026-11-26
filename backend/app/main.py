from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import check_connection

app = FastAPI(
    title="API Hospital - Examen 2"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/")
def root():
    return {
        "status": "ok",
        "service": "API Hospital"
    }


@app.get("/health/db")
def health_db():
    return {
        "database": "ok" if check_connection() else "error"
    }