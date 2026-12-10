
from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db

router = APIRouter(
    prefix="/reservations",
    tags=["Reservations"]
)


@router.get("/", response_model=List[schemas.ReservationResponse])
def read_reservations(db: Session = Depends(get_db)):
    return crud.get_reservations(db)


@router.get("/{reservation_id}", response_model=schemas.ReservationResponse)
def read_reservation(
    reservation_id: int,
    db: Session = Depends(get_db)
):
    reservation = crud.get_reservation(db, reservation_id)

    if reservation is None:
        raise HTTPException(
            status_code=404,
            detail="Reservation not found"
        )

    return reservation


@router.post(
    "/",
    response_model=schemas.ReservationResponse,
    status_code=status.HTTP_201_CREATED
)
def create_reservation(
    reservation: schemas.ReservationCreate,
    db: Session = Depends(get_db)
):
    try:
        return crud.create_reservation(db, reservation)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Reservation ID already exists or book/member does not exist"
        )


@router.put(
    "/{reservation_id}",
    response_model=schemas.ReservationResponse
)
def update_reservation(
    reservation_id: int,
    reservation: schemas.ReservationUpdate,
    db: Session = Depends(get_db)
):
    try:
        updated = crud.update_reservation(
            db, reservation_id, reservation
        )

        if updated is None:
            raise HTTPException(
                status_code=404,
                detail="Reservation not found"
            )

        return updated

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Book/member does not exist or data violates a database constraint"
        )


@router.delete("/{reservation_id}")
def delete_reservation(
    reservation_id: int,
    db: Session = Depends(get_db)
):
    deleted = crud.delete_reservation(db, reservation_id)

    if deleted is None:
        raise HTTPException(
            status_code=404,
            detail="Reservation not found"
        )

    return {
        "message": "Reservation deleted successfully",
        "reservation_id": deleted.Reservation_ID
    }
