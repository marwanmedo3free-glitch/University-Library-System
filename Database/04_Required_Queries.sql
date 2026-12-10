--Query 1: Find all members who currently have overdue book loans.
CREATE VIEW Overdue_Books AS

SELECT
    m.Member_ID,
    m.Full_Name,
    m.Email,
    b.Title,
    bl.Issue_Date,
    bl.Due_Date

FROM Members m

INNER JOIN Book_Loans bl
    ON m.Member_ID = bl.Member_ID

INNER JOIN Books b
    ON bl.Book_ID = b.Book_ID

WHERE bl.Return_Date IS NULL
  AND bl.Due_Date < CAST(GETDATE() AS DATE);
GO

SELECT * FROM Overdue_Books;


--Query 2: Count books published by each publisher that have been loaned more than 10 times.

SELECT
    p.Publisher_ID,
    p.Publisher_Name,
    COUNT(popular.Book_ID) AS Total_Books

FROM Publishers p

LEFT JOIN (
    SELECT
        b.Book_ID,
        b.Publisher_ID

    FROM Books b

    INNER JOIN Book_Loans bl
        ON b.Book_ID = bl.Book_ID

    GROUP BY
        b.Book_ID,
        b.Publisher_ID

    HAVING COUNT(bl.Loan_ID) > 10

) AS popular

ON p.Publisher_ID = popular.Publisher_ID

GROUP BY
    p.Publisher_ID,
    p.Publisher_Name;








--    Problem 1: You're counting loans, not books.

--Suppose one book was borrowed 15 times.

--Your original query counts that as 1 popular book.

--The alternative query counts 15 loan records.

--Problem 2: HAVING is applied at the publisher level.

--Your original query checks whether EACH BOOK has more than 10 loans.

--The alternative checks whether the TOTAL number of loans for each PUBLISHER is more than 10.

--These are completely different conditions!


--INNER JOIN

--Connect books with their loans.



--GROUP BY Book_ID

--Calculate loans for each individual book.



--HAVING COUNT(...) > 10

--Keep only popular books.



--LEFT JOIN Publishers

--Keep ALL publishers, even those with zero popular books.



--GROUP BY Publisher

--Count popular books for each publisher