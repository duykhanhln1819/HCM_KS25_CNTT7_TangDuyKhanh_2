from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models import BookTypeModel, BookModel
from schemas import CreateBook

def add_book(book: CreateBook, db: Session):
    try:
        book_type = db.query(BookTypeModel).filter(
            BookTypeModel.id == book.book_type_id
        ).first()

        if not book_type:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Không tìm thấy loại sách"
            )

        old_book = db.query(BookModel).filter(
            BookModel.title == book.title
        ).first()

        if old_book:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Sách đã tồn tại"
            )

        new_book = BookModel(
            title=book.title,
            price=book.price,
            book_type_id=book.book_type_id
        )

        db.add(new_book)
        db.commit()
        db.refresh(new_book)

        return new_book

    except HTTPException:
        raise
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Lỗi Database"
        )

    
def get_all_book(db: Session):
    return db.query(BookModel).all()

def delete_book_type(id: int, db: Session):
    book_type = db.query(BookTypeModel).filter(BookTypeModel.id == id).first()
    if not book_type:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sách"
        )

    db.delete(book_type)
    db.commit()

    return book_type


