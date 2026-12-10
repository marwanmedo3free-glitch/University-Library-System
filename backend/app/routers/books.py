
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app import crud, schemas
from app.database import get_db


router = APIRouter(
    prefix="/books",
    tags=["Books"]
)


# GET ALL BOOKS

@router.get("/", response_model=List[schemas.BookResponse])
def read_books(
    title: str = None,
    genre: str = None,
    isbn: str = None,
    publisher_id: int = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return crud.get_books(
        db=db,
        title=title,
        genre=genre,
        isbn=isbn,
        publisher_id=publisher_id,
        skip=skip,
        limit=limit
    )


# GET BOOK BY ID
@router.get("/{book_id}", response_model=schemas.BookResponse)
def read_book(book_id: int, db: Session = Depends(get_db)):
    book = crud.get_book(db, book_id)

    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )

    return book


# CREATE BOOK
@router.post(
    "/",
    response_model=schemas.BookResponse,
    status_code=status.HTTP_201_CREATED
)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    return crud.create_book(db, book)


# UPDATE BOOK
@router.put("/{book_id}", response_model=schemas.BookResponse)
def update_book(
    book_id: int,
    book: schemas.BookUpdate,
    db: Session = Depends(get_db)
):
    updated_book = crud.update_book(db, book_id, book)

    if updated_book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )

    return updated_book


# DELETE BOOK
@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    deleted_book = crud.delete_book(db, book_id)

    if deleted_book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )

    return {
        "message": "Book deleted successfully",
        "book_id": deleted_book.Book_ID
    }
