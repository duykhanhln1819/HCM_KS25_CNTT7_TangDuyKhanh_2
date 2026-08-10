from pydantic import BaseModel, ConfigDict

class CreateBook(BaseModel):
    title: str
    price: float
    book_type_id: int

class BookResponse(CreateBook):
    id: int
    model_config = ConfigDict(from_attributes=True)
