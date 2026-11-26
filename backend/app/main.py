from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import get_connection
from app.routers.auth import router as auth_router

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
    allow_headers=["*"],
)

app.include_router(
    auth_router,
    prefix="/auth",
    tags=["auth"]
)


@app.get("/")
def root():
    return {
        "status": "ok",
        "service": "API Hospital"
    }


@app.get("/health/db")
def health_db():
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1 AS ok")
            cursor.fetchone()
        return {"database": "ok"}
    finally:
        connection.close()
