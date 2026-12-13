SELECT * FROM Book_Loans WHERE Return_Date IS NULL;



SELECT b.Title, m.Full_Name, bl.Due_Date 
FROM Books b
INNER JOIN Book_Loans bl ON b.Book_ID = bl.Book_ID
INNER JOIN Members m ON bl.Member_ID = m.Member_ID;