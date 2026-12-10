
CREATE INDEX IDX_Books_Publisher
ON Books(Publisher_ID);

CREATE INDEX IDX_Loans_Book
ON Book_Loans(Book_ID);

CREATE INDEX IDX_Loans_Member
ON Book_Loans(Member_ID);

CREATE INDEX IDX_Loans_DueDate
ON Book_Loans(Due_Date);

CREATE INDEX IDX_Reservations_Member
ON Reservations(Member_ID);
