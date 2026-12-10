
-- ==========================================
-- INSERT PUBLISHERS
-- ==========================================

INSERT INTO Publishers VALUES
(1, 'Pearson', 'United Kingdom', 'info@pearson.com'),
(2, 'OReilly Media', 'United States', 'info@oreilly.com'),
(3, 'McGraw Hill', 'United States', 'info@mcgrawhill.com');


-- ==========================================
-- INSERT BOOKS
-- ==========================================

INSERT INTO Books VALUES
(101, 'Database System Concepts', '9780078022159', 'Database', 2019, 3),
(102, 'Learning Python', '9781098171304', 'Programming', 2023, 2),
(103, 'Artificial Intelligence', '9780134610993', 'AI', 2021, 1),
(104, 'Clean Code', '9780132350884', 'Software Engineering', 2008, 1),
(105, 'SQL Fundamentals', '9780133970777', 'Database', 2020, 3),
(106, 'Fluent Python', '9781492056355', 'Programming', 2022, 2);


-- ==========================================
-- INSERT MEMBERS
-- ==========================================

INSERT INTO Members VALUES
(1, 'Ahmed Mohamed', 'Student', 'ahmed@gmail.com', 'Active'),
(2, 'Sara Ali', 'Student', 'sara@gmail.com', 'Active'),
(3, 'Omar Hassan', 'Faculty', 'omar@gmail.com', 'Active'),
(4, 'Mariam Khaled', 'Staff', 'mariam@gmail.com', 'Active'),
(5, 'Youssef Adel', 'Student', 'youssef@gmail.com', 'Suspended');


-- ==========================================
-- INSERT BOOK LOANS
-- ==========================================

-- 12 historical loans for Book 101

INSERT INTO Book_Loans VALUES
(1001, 101, 1, DATEADD(DAY,-200,GETDATE()), DATEADD(DAY,-186,GETDATE()), DATEADD(DAY,-190,GETDATE())),
(1002, 101, 2, DATEADD(DAY,-180,GETDATE()), DATEADD(DAY,-166,GETDATE()), DATEADD(DAY,-170,GETDATE())),
(1003, 101, 3, DATEADD(DAY,-160,GETDATE()), DATEADD(DAY,-146,GETDATE()), DATEADD(DAY,-150,GETDATE())),
(1004, 101, 4, DATEADD(DAY,-140,GETDATE()), DATEADD(DAY,-126,GETDATE()), DATEADD(DAY,-130,GETDATE())),
(1005, 101, 5, DATEADD(DAY,-120,GETDATE()), DATEADD(DAY,-106,GETDATE()), DATEADD(DAY,-110,GETDATE())),
(1006, 101, 1, DATEADD(DAY,-100,GETDATE()), DATEADD(DAY,-86,GETDATE()), DATEADD(DAY,-90,GETDATE())),
(1007, 101, 2, DATEADD(DAY,-80,GETDATE()), DATEADD(DAY,-66,GETDATE()), DATEADD(DAY,-70,GETDATE())),
(1008, 101, 3, DATEADD(DAY,-60,GETDATE()), DATEADD(DAY,-46,GETDATE()), DATEADD(DAY,-50,GETDATE())),
(1009, 101, 4, DATEADD(DAY,-40,GETDATE()), DATEADD(DAY,-26,GETDATE()), DATEADD(DAY,-30,GETDATE())),
(1010, 101, 5, DATEADD(DAY,-30,GETDATE()), DATEADD(DAY,-16,GETDATE()), DATEADD(DAY,-20,GETDATE())),
(1011, 101, 1, DATEADD(DAY,-20,GETDATE()), DATEADD(DAY,-6,GETDATE()), DATEADD(DAY,-10,GETDATE())),
(1012, 101, 2, DATEADD(DAY,-15,GETDATE()), DATEADD(DAY,-1,GETDATE()), DATEADD(DAY,-5,GETDATE()));


-- Additional loans

INSERT INTO Book_Loans VALUES
(1013, 102, 3, DATEADD(DAY,-30,GETDATE()), DATEADD(DAY,-16,GETDATE()), NULL),
(1014, 103, 1, DATEADD(DAY,-10,GETDATE()), DATEADD(DAY,4,GETDATE()), NULL),
(1015, 104, 4, DATEADD(DAY,-20,GETDATE()), DATEADD(DAY,-6,GETDATE()), DATEADD(DAY,-8,GETDATE())),
(1016, 105, 2, DATEADD(DAY,-5,GETDATE()), DATEADD(DAY,9,GETDATE()), NULL);


-- ==========================================
-- INSERT RESERVATIONS
-- ==========================================

INSERT INTO Reservations VALUES
(2001, 102, 1, GETDATE(), 'Pending'),
(2002, 103, 2, DATEADD(DAY,-2,GETDATE()), 'Fulfilled'),
(2003, 104, 3, DATEADD(DAY,-1,GETDATE()), 'Pending'),
(2004, 105, 5, DATEADD(DAY,-3,GETDATE()), 'Cancelled');
GO


SELECT * FROM Publishers;
SELECT * FROM Books;
SELECT * FROM Members;
SELECT * FROM Book_Loans;
SELECT * FROM Reservations