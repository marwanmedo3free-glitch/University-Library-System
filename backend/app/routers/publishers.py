from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/publishers", tags=["Publishers"])


@router.get("/", response_model=List[schemas.PublisherResponse])
def read_publishers(db: Session = Depends(get_db)):
    return crud.get_publishers(db)


@router.get("/{publisher_id}", response_model=schemas.PublisherResponse)
def read_publisher(publisher_id: int, db: Session = Depends(get_db)):
    publisher = crud.get_publisher(db, publisher_id)

    if publisher is None:
        raise HTTPException(status_code=404, detail="Publisher not found")

    return publisher


@router.post(
    "/",
    response_model=schemas.PublisherResponse,
    status_code=status.HTTP_201_CREATED
)
def create_publisher(
    publisher: schemas.PublisherCreate,
    db: Session = Depends(get_db)
):
    try:
        return crud.create_publisher(db, publisher)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Publisher ID or contact email already exists"
        )


@router.put("/{publisher_id}", response_model=schemas.PublisherResponse)
def update_publisher(
    publisher_id: int,
    publisher: schemas.PublisherUpdate,
    db: Session = Depends(get_db)
):
    try:
        updated = crud.update_publisher(db, publisher_id, publisher)

        if updated is None:
            raise HTTPException(status_code=404, detail="Publisher not found")

        return updated

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Contact email already exists or data violates a database constraint"
        )


@router.delete("/{publisher_id}")
def delete_publisher(publisher_id: int, db: Session = Depends(get_db)):
    try:
        deleted = crud.delete_publisher(db, publisher_id)

        if deleted is None:
            raise HTTPException(status_code=404, detail="Publisher not found")

        return {
            "message": "Publisher deleted successfully",
            "publisher_id": deleted.Publisher_ID
        }

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Cannot delete publisher because related books exist"
        )