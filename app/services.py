# app/services.py
from sqlalchemy.orm import Session
from app.models import Hotel, User

def get_hotels(db: Session, sort_by=None):
    query = db.query(Hotel)
    if sort_by == "rating":
        query = query.order_by(Hotel.rating.desc())
    elif sort_by == "rooms":
        query = query.order_by(Hotel.rooms.desc())
    return query.all()


def book_room(db: Session, username, hotel_name, room_count):
    user = db.query(User).filter(User.username == username).first()
    hotel = db.query(Hotel).filter(Hotel.name == hotel_name).first()

    if not user or not hotel:
        return "User or Hotel not found"

    if hotel.rooms < room_count:
        return "Not enough rooms available"

    hotel.rooms -= room_count
    cost = room_count * hotel.price
    user.total_cost += cost

    db.commit()
    return f"Booking successful. Cost = {cost}"
