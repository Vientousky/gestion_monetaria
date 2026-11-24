from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel

from src.core.database import engine
from src.module.categoria.router import router as RT_CT
from src.module.movimiento.router import router as RT_MT
from src.module.usuario.router import router as RT_US

from . import models  # noqa: F401  (registra todas las tablas)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Solo desarrollo: crea las tablas si no existen.
    # Cuando agregues Alembic, elimina esta línea.
    SQLModel.metadata.create_all(engine)
    yield


app = FastAPI(title="Gestión de Monetaria", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5432", "http://localhost:3000"],  # tu frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(RT_US)
app.include_router(RT_CT)
app.include_router(RT_MT)


@app.get("/health", tags=["Health"])
def health():
    return {"status": "ok"}
