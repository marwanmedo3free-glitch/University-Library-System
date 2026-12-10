
from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    ForeignKey,
    CheckConstraint,
    text
)
from sqlalchemy.orm import relationship

from app.database import Base


# ==========================================
# 1. PUBLISHERS
# ==========================================

class Publisher(Base):
    __tablename__ = "Publishers"

    Publisher_ID = Column(Integer, primary_key=True, autoincrement=False)
    Publisher_Name = Column(String(100), nullable=False)
    Country = Column(String(50))
    Contact_Email = Column(String(100), unique=True)

    # Relationships
    books = relationship("Book", back_populates="publisher")


# ==========================================
# 2. BOOKS
# ==========================================

class Book(Base):
    __tablename__ = "Books"

    Book_ID = Column(Integer, primary_key=True, autoincrement=False)
    Title = Column(String(150), nullable=False)
    ISBN = Column(String(20), unique=True, nullable=False)
    Genre = Column(String(50))
    Publication_Year = Column(Integer)

    Publisher_ID = Column(
        Integer,
        ForeignKey("Publishers.Publisher_ID", name="FK_Books_Publishers")
    )

    __table_args__ = (
        CheckConstraint(
            "Publication_Year BETWEEN 1000 AND 2100",
            name="CHK_Publication_Year"
        ),
    )

    # Relationships
    publisher = relationship("Publisher", back_populates="books")
    loans = relationship("BookLoan", back_populates="book")
    reservations = relationship("Reservation", back_populates="book")


# ==========================================
# 3. MEMBERS
# ==========================================

class Member(Base):
    __tablename__ = "Members"

    Member_ID = Column(Integer, primary_key=True, autoincrement=False)
    Full_Name = Column(String(100), nullable=False)
    Member_Type = Column(String(20))
    Email = Column(String(100), unique=True, nullable=False)

    Status = Column(
        String(20),
        server_default=text("'Active'")
    )

    __table_args__ = (
        CheckConstraint(
            "Member_Type IN ('Student', 'Faculty', 'Staff')",
            name="CK_Members_Member_Type"
        ),
        CheckConstraint(
            "Status IN ('Active', 'Suspended')",
            name="CK_Members_Status"
        ),
    )

    # Relationships
    loans = relationship("BookLoan", back_populates="member")
    reservations = relationship("Reservation", back_populates="member")


# ==========================================
# 4. BOOK LOANS
# ==========================================

class BookLoan(Base):
    __tablename__ = "Book_Loans"

    Loan_ID = Column(Integer, primary_key=True, autoincrement=False)

    Book_ID = Column(
        Integer,
        ForeignKey("Books.Book_ID", name="FK_Loans_Books"),
        nullable=False
    )

    Member_ID = Column(
        Integer,
        ForeignKey("Members.Member_ID", name="FK_Loans_Members"),
        nullable=False
    )

    Issue_Date = Column(Date, nullable=False)
    Due_Date = Column(Date, nullable=False)
    Return_Date = Column(Date)

    __table_args__ = (
        CheckConstraint(
            "Due_Date >= Issue_Date",
            name="CHK_Loan_Dates"
        ),
        CheckConstraint(
            "Return_Date IS NULL OR Return_Date >= Issue_Date",
            name="CHK_Return_Date"
        ),
    )

    # Relationships
    book = relationship("Book", back_populates="loans")
    member = relationship("Member", back_populates="loans")


# ==========================================
# 5. RESERVATIONS
# ==========================================

class Reservation(Base):
    __tablename__ = "Reservations"

    Reservation_ID = Column(Integer, primary_key=True, autoincrement=False)

    Book_ID = Column(
        Integer,
        ForeignKey("Books.Book_ID", name="FK_Reservations_Books"),
        nullable=False
    )

    Member_ID = Column(
        Integer,
        ForeignKey("Members.Member_ID", name="FK_Reservations_Members"),
        nullable=False
    )

    Reservation_Date = Column(Date, nullable=False)

    Status = Column(
        String(20),
        server_default=text("'Pending'")
    )

    __table_args__ = (
        CheckConstraint(
            "Status IN ('Pending', 'Fulfilled', 'Cancelled')",
            name="CK_Reservations_Status"
        ),
    )

    # Relationships
    book = relationship("Book", back_populates="reservations")
    member = relationship("Member", back_populates="reservations")
