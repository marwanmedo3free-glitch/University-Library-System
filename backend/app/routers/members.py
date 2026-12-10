
from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db


router = APIRouter(
    prefix="/members",
    tags=["Members"]
)


@router.get("/", response_model=List[schemas.MemberResponse])
def read_members(db: Session = Depends(get_db)):
    return crud.get_members(db)


@router.get("/{member_id}", response_model=schemas.MemberResponse)
def read_member(member_id: int, db: Session = Depends(get_db)):
    member = crud.get_member(db, member_id)

    if member is None:
        raise HTTPException(
            status_code=404,
            detail="Member not found"
        )

    return member


@router.post(
    "/",
    response_model=schemas.MemberResponse,
    status_code=status.HTTP_201_CREATED
)
def create_member(
    member: schemas.MemberCreate,
    db: Session = Depends(get_db)
):
    try:
        return crud.create_member(db, member)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Member ID or email already exists"
        )


@router.put("/{member_id}", response_model=schemas.MemberResponse)
def update_member(
    member_id: int,
    member: schemas.MemberUpdate,
    db: Session = Depends(get_db)
):
    try:
        updated_member = crud.update_member(db, member_id, member)

        if updated_member is None:
            raise HTTPException(
                status_code=404,
                detail="Member not found"
            )

        return updated_member

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Member email already exists or data violates a database constraint"
        )


@router.delete("/{member_id}")
def delete_member(
    member_id: int,
    db: Session = Depends(get_db)
):
    try:
        deleted_member = crud.delete_member(db, member_id)

        if deleted_member is None:
            raise HTTPException(
                status_code=404,
                detail="Member not found"
            )

        return {
            "message": "Member deleted successfully",
            "member_id": deleted_member.Member_ID
        }

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Cannot delete member because related loans or reservations exist"
        )
