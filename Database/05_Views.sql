--Book Popularity

CREATE VIEW Book_Popularity AS

SELECT
    b.Book_ID,
    b.Title,
    p.Publisher_Name,
    COUNT(bl.Loan_ID) AS Total_Loans

FROM Books b

INNER JOIN Publishers p
    ON b.Publisher_ID = p.Publisher_ID

LEFT JOIN Book_Loans bl
    ON b.Book_ID = bl.Book_ID

GROUP BY
    b.Book_ID,
    b.Title,
    p.Publisher_Name;
GO

SELECT *
FROM Book_Popularity
ORDER BY Total_Loans DESC;

--Find the top 5 most borrowed books

SELECT TOP 5
    b.Title,
    COUNT(bl.Loan_ID) AS Total_Loans

FROM Books b

INNER JOIN Book_Loans bl
    ON b.Book_ID = bl.Book_ID

GROUP BY
    b.Book_ID,
    b.Title

ORDER BY Total_Loans DESC;

--Find members who have never borrowed a book

SELECT
    m.Member_ID,
    m.Full_Name

FROM Members m

WHERE NOT EXISTS (
    SELECT 1
    FROM Book_Loans bl
    WHERE bl.Member_ID = m.Member_ID
);


--Count books by genre

SELECT
    Genre,
    COUNT(*) AS Total_Books

FROM Books

GROUP BY Genre

ORDER BY Total_Books DESC;


--Find pending reservations

SELECT
    m.Full_Name,
    b.Title,
    r.Reservation_Date

FROM Reservations r

INNER JOIN Members m
    ON r.Member_ID = m.Member_ID

INNER JOIN Books b
    ON r.Book_ID = b.Book_ID

WHERE r.Status = 'Pending';

--Calculate total loans for each member

SELECT
    m.Member_ID,
    m.Full_Name,
    COUNT(bl.Loan_ID) AS Total_Loans

FROM Members m

LEFT JOIN Book_Loans bl
    ON m.Member_ID = bl.Member_ID

GROUP BY
    m.Member_ID,
    m.Full_Name

ORDER BY Total_Loans DESC;

