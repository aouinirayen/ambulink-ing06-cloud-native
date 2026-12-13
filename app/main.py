"""Minimal fictional ambulance API for AmbuLink PFE ING-06."""
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, Integer, String, select, text
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./local.db")
engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


class Ambulance(Base):
    __tablename__ = "ambulances"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    label: Mapped[str] = mapped_column(String(80), nullable=False, unique=True)
    status: Mapped[str] = mapped_column(String(25), nullable=False, default="available")


class AmbulanceCreate(BaseModel):
    label: str = Field(min_length=2, max_length=80)
    status: str = Field(default="available", pattern="^(available|on_mission|maintenance)$")


class AmbulanceView(AmbulanceCreate):
    id: int


@asynccontextmanager
async def lifespan(app: FastAPI):
    # For a prototype only. Real production systems use migrations (e.g. Alembic).
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="AmbuLink ING-06 Prototype", version="0.1.0", lifespan=lifespan)


@app.get("/health")
def health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except Exception:
        raise HTTPException(status_code=503, detail="Database unavailable")
    return {"status": "ok"}


@app.get("/ambulances", response_model=list[AmbulanceView])
def list_ambulances():
    with SessionLocal() as session:
        return session.scalars(select(Ambulance).order_by(Ambulance.id)).all()


@app.post("/ambulances", response_model=AmbulanceView, status_code=201)
def create_ambulance(payload: AmbulanceCreate):
    with SessionLocal() as session:
        if session.scalar(select(Ambulance).where(Ambulance.label == payload.label)):
            raise HTTPException(status_code=409, detail="Ambulance label already exists")
        ambulance = Ambulance(label=payload.label, status=payload.status)
        session.add(ambulance)
        session.commit()
        session.refresh(ambulance)
        return ambulance
