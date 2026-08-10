from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class BookTypeModel(Base):
    __tablename__ = "genres"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False, unique=True)

    books = relationship("BookModel", back_populates="book_type")

class BookModel(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(50), nullable=False, unique=True)
    price = Column(Float, nullable=False)
    book_type_id = Column(Integer, ForeignKey("book_type.id"), nullable=False)

    book_type = relationship("BooKTypeModel", back_populates="books")