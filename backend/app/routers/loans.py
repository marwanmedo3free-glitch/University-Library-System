
from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/loans", tags=["Loans"])


@router.get("/overdue", response_model=List[schemas.LoanResponse])
def read_overdue_loans(db: Session = Depends(get_db)):
    return crud.get_overdue_loans(db)


@router.get("/", response_model=List[schemas.LoanResponse])
def read_loans(db: Session = Depends(get_db)):
    return crud.get_loans(db)

@router.get("/availability/{book_id}")
def check_book_availability(
    book_id: int,
    db: Session = Depends(get_db)
):
    available = crud.is_book_available(db, book_id)

    if available is None:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    return {
        "book_id": book_id,
        "available": available,
        "message": (
            "Book is available"
            if available
            else "Book is currently borrowed"
        )
    }
    
@router.get("/{loan_id}", response_model=schemas.LoanResponse)
def read_loan(loan_id: int, db: Session = Depends(get_db)):
    loan = crud.get_loan(db, loan_id)

    if loan is None:
        raise HTTPException(status_code=404, detail="Loan not found")

    return loan


@router.post(
    "/",
    response_model=schemas.LoanResponse,
    status_code=status.HTTP_201_CREATED
)
def create_loan(
    loan: schemas.LoanCreate,
    db: Session = Depends(get_db)
):
    try:
        return crud.create_loan(db, loan)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Loan ID already exists or database constraint violated"
        )

@router.put("/{loan_id}", response_model=schemas.LoanResponse)
def update_loan(
    loan_id: int,
    loan: schemas.LoanUpdate,
    db: Session = Depends(get_db)
):
    try:
        updated = crud.update_loan(db, loan_id, loan)

        if updated is None:
            raise HTTPException(status_code=404, detail="Loan not found")

        return updated

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Book/member does not exist or loan dates violate a database constraint"
        )


@router.delete("/{loan_id}")
def delete_loan(loan_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_loan(db, loan_id)

    if deleted is None:
        raise HTTPException(status_code=404, detail="Loan not found")

    return {
        "message": "Loan deleted successfully",
        "loan_id": deleted.Loan_ID
    }
