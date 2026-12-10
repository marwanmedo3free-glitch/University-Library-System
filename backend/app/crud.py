
from sqlalchemy.orm import Session

from app import models, schemas
from datetime import date

from sqlalchemy import func
# ==========================================
# GET ALL BOOKS
# ==========================================


def get_books(
    db: Session,
    title: str = None,
    genre: str = None,
    isbn: str = None,
    publisher_id: int = None,
    skip: int = 0,
    limit: int = 100
):
    query = db.query(models.Book)

    # Search by title
    if title:
        query = query.filter(
            models.Book.Title.ilike(f"%{title}%")
        )

    # Filter by genre
    if genre:
        query = query.filter(
            models.Book.Genre.ilike(f"%{genre}%")
        )

    # Search by ISBN
    if isbn:
        query = query.filter(
            models.Book.ISBN.ilike(f"%{isbn}%")
        )

    # Filter by publisher
    if publisher_id is not None:
        query = query.filter(
            models.Book.Publisher_ID == publisher_id
        )

    return (
    query
    .order_by(models.Book.Book_ID)
    .offset(skip)
    .limit(limit)
    .all()
)


# ==========================================
# GET BOOK BY ID
# ==========================================

def get_book(db: Session, book_id: int):
    return (
        db.query(models.Book)
        .filter(models.Book.Book_ID == book_id)
        .first()
    )


# ==========================================
# CREATE BOOK
# ==========================================

def create_book(db: Session, book: schemas.BookCreate):
    db_book = models.Book(**book.model_dump())

    db.add(db_book)
    db.commit()
    db.refresh(db_book)

    return db_book


# ==========================================
# UPDATE BOOK
# ==========================================

def update_book(
    db: Session,
    book_id: int,
    book_data: schemas.BookUpdate
):
    db_book = get_book(db, book_id)

    if db_book is None:
        return None

    update_data = book_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_book, key, value)

    db.commit()
    db.refresh(db_book)

    return db_book


# ==========================================
# DELETE BOOK
# ==========================================

def delete_book(db: Session, book_id: int):
    db_book = get_book(db, book_id)

    if db_book is None:
        return None

    db.delete(db_book)
    db.commit()

    return db_book


# ==========================================
# MEMBERS CRUD
# ==========================================

def get_members(db: Session):
    return db.query(models.Member).all()


def get_member(db: Session, member_id: int):
    return (
        db.query(models.Member)
        .filter(models.Member.Member_ID == member_id)
        .first()
    )


def create_member(db: Session, member: schemas.MemberCreate):
    db_member = models.Member(**member.model_dump())

    db.add(db_member)
    db.commit()
    db.refresh(db_member)

    return db_member


def update_member(
    db: Session,
    member_id: int,
    member_data: schemas.MemberUpdate
):
    db_member = get_member(db, member_id)

    if db_member is None:
        return None

    update_data = member_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_member, key, value)

    db.commit()
    db.refresh(db_member)

    return db_member


def delete_member(db: Session, member_id: int):
    db_member = get_member(db, member_id)

    if db_member is None:
        return None

    db.delete(db_member)
    db.commit()

    return db_member

def get_publishers(db: Session):
    return db.query(models.Publisher).all()


def get_publisher(db: Session, publisher_id: int):
    return (
        db.query(models.Publisher)
        .filter(models.Publisher.Publisher_ID == publisher_id)
        .first()
    )


def create_publisher(db: Session, publisher: schemas.PublisherCreate):
    db_publisher = models.Publisher(**publisher.model_dump())
    db.add(db_publisher)
    db.commit()
    db.refresh(db_publisher)
    return db_publisher


def update_publisher(db: Session, publisher_id: int, publisher_data: schemas.PublisherUpdate):
    db_publisher = get_publisher(db, publisher_id)

    if db_publisher is None:
        return None

    update_data = publisher_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_publisher, key, value)

    db.commit()
    db.refresh(db_publisher)
    return db_publisher


def delete_publisher(db: Session, publisher_id: int):
    db_publisher = get_publisher(db, publisher_id)

    if db_publisher is None:
        return None

    db.delete(db_publisher)
    db.commit()
    return db_publisher



from datetime import date


def get_loans(db: Session):
    return db.query(models.BookLoan).all()


def get_loan(db: Session, loan_id: int):
    return (
        db.query(models.BookLoan)
        .filter(models.BookLoan.Loan_ID == loan_id)
        .first()
    )


def get_overdue_loans(db: Session):
    return (
        db.query(models.BookLoan)
        .filter(
            models.BookLoan.Due_Date < date.today(),
            models.BookLoan.Return_Date.is_(None)
        )
        .all()
    )


def create_loan(db: Session, loan: schemas.LoanCreate):

    # Check book availability
    available = is_book_available(db, loan.Book_ID)

    if available is None:
        raise ValueError("Book not found")

    if not available:
        raise ValueError("Book is already borrowed")

    # Check member
    member = (
        db.query(models.Member)
        .filter(models.Member.Member_ID == loan.Member_ID)
        .first()
    )

    if member is None:
        raise ValueError("Member not found")

    if member.Status != "Active":
        raise ValueError("Suspended members cannot borrow books")

    # Check dates
    if loan.Due_Date < loan.Issue_Date:
        raise ValueError("Due date cannot be earlier than issue date")

    # Create loan
    db_loan = models.BookLoan(**loan.model_dump())

    db.add(db_loan)
    db.commit()
    db.refresh(db_loan)

    return db_loan


def update_loan(db: Session, loan_id: int, loan_data: schemas.LoanUpdate):
    db_loan = get_loan(db, loan_id)

    if db_loan is None:
        return None

    update_data = loan_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_loan, key, value)

    db.commit()
    db.refresh(db_loan)
    return db_loan


def delete_loan(db: Session, loan_id: int):
    db_loan = get_loan(db, loan_id)

    if db_loan is None:
        return None

    db.delete(db_loan)
    db.commit()
    return db_loan



def get_reservations(db: Session):
    return db.query(models.Reservation).all()


def get_reservation(db: Session, reservation_id: int):
    return (
        db.query(models.Reservation)
        .filter(
            models.Reservation.Reservation_ID == reservation_id
        )
        .first()
    )


def create_reservation(
    db: Session,
    reservation: schemas.ReservationCreate
):
    db_reservation = models.Reservation(**reservation.model_dump())

    db.add(db_reservation)
    db.commit()
    db.refresh(db_reservation)

    return db_reservation


def update_reservation(
    db: Session,
    reservation_id: int,
    reservation_data: schemas.ReservationUpdate
):
    db_reservation = get_reservation(db, reservation_id)

    if db_reservation is None:
        return None

    update_data = reservation_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_reservation, key, value)

    db.commit()
    db.refresh(db_reservation)

    return db_reservation


def delete_reservation(db: Session, reservation_id: int):
    db_reservation = get_reservation(db, reservation_id)

    if db_reservation is None:
        return None

    db.delete(db_reservation)
    db.commit()

    return db_reservation


def is_book_available(db: Session, book_id: int):
    book = (
        db.query(models.Book)
        .filter(models.Book.Book_ID == book_id)
        .first()
    )

    if book is None:
        return None

    active_loan = (
        db.query(models.BookLoan)
        .filter(
            models.BookLoan.Book_ID == book_id,
            models.BookLoan.Return_Date.is_(None)
        )
        .first()
    )

    return active_loan is None

def get_dashboard_stats(db: Session):
    total_books = (
        db.query(func.count(models.Book.Book_ID)).scalar() or 0
    )

    total_members = (
        db.query(func.count(models.Member.Member_ID)).scalar() or 0
    )

    total_publishers = (
        db.query(func.count(models.Publisher.Publisher_ID)).scalar() or 0
    )

    active_loans = (
        db.query(func.count(models.BookLoan.Loan_ID))
        .filter(models.BookLoan.Return_Date.is_(None))
        .scalar() or 0
    )

    overdue_loans = (
        db.query(func.count(models.BookLoan.Loan_ID))
        .filter(
            models.BookLoan.Due_Date < date.today(),
            models.BookLoan.Return_Date.is_(None)
        )
        .scalar() or 0
    )

    pending_reservations = (
        db.query(func.count(models.Reservation.Reservation_ID))
        .filter(models.Reservation.Status == "Pending")
        .scalar() or 0
    )

    return {
        "total_books": total_books,
        "total_members": total_members,
        "total_publishers": total_publishers,
        "active_loans": active_loans,
        "overdue_loans": overdue_loans,
        "pending_reservations": pending_reservations
    }