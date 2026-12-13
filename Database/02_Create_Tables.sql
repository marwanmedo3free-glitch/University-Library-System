-- Drop old tables if they exist
DROP TABLE IF EXISTS Reservations;
DROP TABLE IF EXISTS Book_Loans;
DROP TABLE IF EXISTS Books;
DROP TABLE IF EXISTS Members;
DROP TABLE IF EXISTS Publishers;
GO

-- ==========================================
-- 1. PUBLISHERS
-- ==========================================

CREATE TABLE Publishers (
    Publisher_ID INT PRIMARY KEY,
    Publisher_Name VARCHAR(100) NOT NULL,
    Country VARCHAR(50),
    Contact_Email VARCHAR(100) UNIQUE
);

-- ==========================================
-- 2. BOOKS
-- ==========================================

CREATE TABLE Books (
    Book_ID INT PRIMARY KEY,
    Title VARCHAR(150) NOT NULL,
    ISBN VARCHAR(20) UNIQUE NOT NULL,
    Genre VARCHAR(50),
    Publication_Year INT,
    Publisher_ID INT,

    CONSTRAINT FK_Books_Publishers
        FOREIGN KEY (Publisher_ID)
        REFERENCES Publishers(Publisher_ID),

    CONSTRAINT CHK_Publication_Yearvar 
        CHECK (Publication_Year BETWEEN 1000 AND 2100)
);

-- ==========================================
-- 3. MEMBERS
-- ==========================================

CREATE TABLE Members (
    Member_ID INT PRIMARY KEY,
    Full_Name VARCHAR(100) NOT NULL,

    Member_Type VARCHAR(20)
        CHECK (Member_Type IN ('Student', 'Faculty', 'Staff')),

    Email VARCHAR(100) UNIQUE NOT NULL,

    Status VARCHAR(20) DEFAULT 'Active'
        CHECK (Status IN ('Active', 'Suspended'))
);

-- ==========================================
-- 4. BOOK LOANS
-- ==========================================

CREATE TABLE Book_Loans (
    Loan_ID INT PRIMARY KEY,
    Book_ID INT NOT NULL,
    Member_ID INT NOT NULL,
    Issue_Date DATE NOT NULL,
    Due_Date DATE NOT NULL,
    Return_Date DATE,

    CONSTRAINT FK_Loans_Books
        FOREIGN KEY (Book_ID)
        REFERENCES Books(Book_ID),

    CONSTRAINT FK_Loans_Members
        FOREIGN KEY (Member_ID)
        REFERENCES Members(Member_ID),

    CONSTRAINT CHK_Loan_Dates
        CHECK (Due_Date >= Issue_Date),

    CONSTRAINT CHK_Return_Date
        CHECK (Return_Date IS NULL OR Return_Date >= Issue_Date)
);

-- ==========================================
-- 5. RESERVATIONS
-- ==========================================

CREATE TABLE Reservations (
    Reservation_ID INT PRIMARY KEY,
    Book_ID INT NOT NULL,
    Member_ID INT NOT NULL,
    Reservation_Date DATE NOT NULL,

    Status VARCHAR(20) DEFAULT 'Pending'
        CHECK (Status IN ('Pending', 'Fulfilled', 'Cancelled')),

    CONSTRAINT FK_Reservations_Books
        FOREIGN KEY (Book_ID)
        REFERENCES Books(Book_ID),

    CONSTRAINT FK_Reservations_Members
        FOREIGN KEY (Member_ID)
        REFERENCES Members(Member_ID)
);
GO

