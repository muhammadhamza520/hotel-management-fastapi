# app/models.py
from sqlalchemy import Column, Integer, String
from app.database import Base

class Hotel(Base):
    __tablename__ = "hotels"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True)
    rooms = Column(Integer)
    location = Column(String)
    rating = Column(Integer)
    price = Column(Integer)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True)
    total_cost = Column(Integer, default=0)
