
from pydantic import BaseModel, ConfigDict, Field
from typing import Optional , Literal
from datetime import date

# ==========================================
# BOOK SCHEMAS
# ==========================================

# Shared book fields
class BookBase(BaseModel):
    Title: str = Field(min_length=1, max_length=150)
    ISBN: str = Field(min_length=1, max_length=20)
    Genre: Optional[str] = Field(default=None, max_length=50)
    Publication_Year: Optional[int] = Field(
        default=None,
        ge=1000,
        le=2100
    )
    Publisher_ID: Optional[int] = None


# Schema for creating a book
class BookCreate(BookBase):
    Book_ID: int = Field(gt=0)


# Schema for updating a book
class BookUpdate(BaseModel):
    Title: Optional[str] = Field(default=None, min_length=1, max_length=150)
    ISBN: Optional[str] = Field(default=None, min_length=1, max_length=20)
    Genre: Optional[str] = Field(default=None, max_length=50)
    Publication_Year: Optional[int] = Field(default=None, ge=1000, le=2100)
    Publisher_ID: Optional[int] = None


# Schema for returning a book
class BookResponse(BookBase):
    Book_ID: int

    model_config = ConfigDict(from_attributes=True)


from typing import Literal


# ==========================================
# MEMBER SCHEMAS
# ==========================================

class MemberBase(BaseModel):
    Full_Name: str = Field(min_length=1, max_length=100)

    Member_Type: Literal["Student", "Faculty", "Staff"]

    Email: str = Field(min_length=1, max_length=100)

    Status: Literal["Active", "Suspended"] = "Active"


class MemberCreate(MemberBase):
    Member_ID: int = Field(gt=0)


class MemberUpdate(BaseModel):
    Full_Name: Optional[str] = Field(default=None, min_length=1, max_length=100)

    Member_Type: Optional[Literal["Student", "Faculty", "Staff"]] = None

    Email: Optional[str] = Field(default=None, min_length=1, max_length=100)

    Status: Optional[Literal["Active", "Suspended"]] = None


class MemberResponse(MemberBase):
    Member_ID: int

    model_config = ConfigDict(from_attributes=True)

class PublisherBase(BaseModel):
    Publisher_Name: str = Field(min_length=1, max_length=100)
    Country: Optional[str] = Field(default=None, max_length=50)
    Contact_Email: Optional[str] = Field(default=None, max_length=100)


class PublisherCreate(PublisherBase):
    Publisher_ID: int = Field(gt=0)


class PublisherUpdate(BaseModel):
    Publisher_Name: Optional[str] = Field(default=None, min_length=1, max_length=100)
    Country: Optional[str] = Field(default=None, max_length=50)
    Contact_Email: Optional[str] = Field(default=None, max_length=100)


class PublisherResponse(PublisherBase):
    Publisher_ID: int
    model_config = ConfigDict(from_attributes=True)
    
    

class LoanBase(BaseModel):
    Book_ID: int = Field(gt=0)
    Member_ID: int = Field(gt=0)
    Issue_Date: date
    Due_Date: date
    Return_Date: Optional[date] = None


class LoanCreate(LoanBase):
    Loan_ID: int = Field(gt=0)


class LoanUpdate(BaseModel):
    Book_ID: Optional[int] = Field(default=None, gt=0)
    Member_ID: Optional[int] = Field(default=None, gt=0)
    Issue_Date: Optional[date] = None
    Due_Date: Optional[date] = None
    Return_Date: Optional[date] = None


class LoanResponse(LoanBase):
    Loan_ID: int
    model_config = ConfigDict(from_attributes=True)



class ReservationBase(BaseModel):
    Book_ID: int = Field(gt=0)
    Member_ID: int = Field(gt=0)
    Reservation_Date: date
    Status: Literal["Pending", "Fulfilled", "Cancelled"] = "Pending"


class ReservationCreate(ReservationBase):
    Reservation_ID: int = Field(gt=0)


class ReservationUpdate(BaseModel):
    Book_ID: Optional[int] = Field(default=None, gt=0)
    Member_ID: Optional[int] = Field(default=None, gt=0)
    Reservation_Date: Optional[date] = None
    Status: Optional[Literal["Pending", "Fulfilled", "Cancelled"]] = None


class ReservationResponse(ReservationBase):
    Reservation_ID: int
    model_config = ConfigDict(from_attributes=True)
    
    
class DashboardStatsResponse(BaseModel):
    total_books: int
    total_members: int
    total_publishers: int
    active_loans: int
    overdue_loans: int
    pending_reservations: int