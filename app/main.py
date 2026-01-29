# app/main.py
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app import models
from app.services import get_hotels, book_room
from app.schemas import BookingRequest

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Hotel Management System with PostgreSQL")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/hotels")
def list_hotels(sort_by: str | None = None, db: Session = Depends(get_db)):
    return get_hotels(db, sort_by)


@app.post("/book")
def book(data: BookingRequest, db: Session = Depends(get_db)):
    return {"result": book_room(db, data.username, data.hotel_name, data.rooms)}

@app.get("/")
def home():
    return {"message": "Hotel Management API is running 🚀"}
