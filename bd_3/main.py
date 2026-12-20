from contextlib import asynccontextmanager
from typing import Optional

from fastapi import Depends, FastAPI, HTTPException, Query
from sqlalchemy.orm import Session

from database import Base, SessionLocal, engine
from models import Master
from schemas import MasterOut

categories = [
    {"id": 1, "name": "Стрижки и укладки"},
    {"id": 2, "name": "Маникюр и педикюр"},
    {"id": 3, "name": "Брови и ресницы"},
    {"id": 4, "name": "Спа-процедуры"},
]

services = [
    {"id": 1, "name": "Женская стрижка", "category_id": 1, "price": 1500},
    {"id": 2, "name": "Мужская стрижка", "category_id": 1, "price": 1000},
]


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        if db.query(Master).count() == 0:
            db.add_all([
                Master(name="Анна", specialization="Парикмахер"),
                Master(name="Мария", specialization="Визажист"),
            ])
            db.commit()
    finally:
        db.close()

    yield


app = FastAPI(lifespan=lifespan)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/masters", response_model=list[MasterOut])
def list_masters(
    specialization: Optional[str] = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(Master)
    if specialization is not None:
        query = query.filter(Master.specialization == specialization)
    return query.order_by(Master.id).all()


@app.get("/masters/{master_id}", response_model=MasterOut)
def get_master(master_id: int, db: Session = Depends(get_db)):
    master = db.query(Master).filter(Master.id == master_id).first()
    if master is None:
        raise HTTPException(status_code=404, detail="Master not found")
    return master