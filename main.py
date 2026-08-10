from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import Base, engine, get_db
import service
from schemas import CreateBook, BookResponse
app = FastAPI()

raw_books = [ 
{"title": "  Clean Code  ", "price": 450000, "status": "available"}, 
{"title": "the pragmatic programmer", "price": 550000, "status": "available"}, 
{"title": "Design Patterns", "price": 850000, "status": "borrowed"}, 
{"title": "Intro Python 101", "price": 120000, "status": "maintenance"}, 
{"title": "Understanding FastAPI", "price": 380000, "status": "available"} 
]

def clean_and_validate_books(title:str):
    text = title.strip().upper()
    if len(text) > 5:
        return text

    return None

def search_books(price_input, status_input=None):
    result = []

    if status_input is None:
        for t in raw_books:
            if t["price"] <= price_input:
                result.append(t)
    else:
        for t in raw_books:
            if t["price"] <= price_input and t["status"] == status_input:
                result.append(t)
    return result

def sort_books_by_price_desc():
    n = len(raw_books)

    for i in range(n):
        for j in range(n - i - 1):
            if raw_books[j]["price"] < raw_books[j + 1]["price"]:
                raw_books[j], raw_books[j + 1] = raw_books[j + 1], raw_books[j]

    return raw_books


@app.get("/search_book")
def search_book(price: float = None, status: str = None):
    result = []
    for book in raw_books:
        if price is not None and book["price"] > price:
            continue
        if status is not None and book["status"] != status:
            continue
        result.append(book)
    return result
@app.get("/sort_book")
def sort_books_by_price_desc():
    result = sorted(
        raw_books,
        key=lambda book: book["price"],
        reverse=True
    )
    return result

Base.metadata.create_all(bind=engine)

@app.post("/rooms")
def add_room(room: CreateBook, db: Session = Depends(get_db)):
    return service.add_book(room, db)

@app.get("/books")
def get_all_books(db: Session = Depends(get_db)):
    return service.get_all_book(db)

@app.delete("/room-types/{id}")
def delete_room_type(id: int, db: Session = Depends(get_db)):
    return service.delete_book_type(id, db)