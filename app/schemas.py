# app/schemas.py
from pydantic import BaseModel

class HotelOut(BaseModel):
    name: str
    rooms: int
    location: str
    rating: int
    price: int

    class Config:
        orm_mode = True


class BookingRequest(BaseModel):
    username: str
    hotel_name: str
    rooms: int
