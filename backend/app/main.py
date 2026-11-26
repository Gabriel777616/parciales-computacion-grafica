from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import check_connection
from app.routers.auth import router as auth_router
from app.routers.usuarios import router as usuarios_router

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

app.include_router(
    auth_router,
    prefix="/auth",
    tags=["auth"]
)

app.include_router(
    usuarios_router,
    prefix="/usuarios",
    tags=["usuarios"]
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