-- MySQL 8.0.16+ | Select a practice database before running.
-- This temporary table exists only in the current connection.
DROP TEMPORARY TABLE IF EXISTS demo_students;
CREATE TEMPORARY TABLE demo_students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    student_name VARCHAR(50) NOT NULL,
    age INT NOT NULL CHECK (age > 0),
    department VARCHAR(30) NOT NULL,
    marks INT NOT NULL CHECK (marks BETWEEN 0 AND 100)
) ENGINE=InnoDB;

INSERT INTO demo_students (student_name, age, department, marks) VALUES
    ('Lokesh', 22, 'CSE', 85),
    ('Rahul', 21, 'ECE', 75),
    ('Priya', 22, 'CSE', 92),
    ('Arjun', 21, 'IT', 35),
    ('Sneha', 22, 'ECE', 88);

-- 1. Who needs help? A score of 40 passes.
SELECT student_id, student_name, department, marks,
       CASE WHEN marks >= 40 THEN 'Pass' ELSE 'Fail' END AS result
FROM demo_students
ORDER BY marks, student_id;

-- 2. Show all top scorers, including ties.
SELECT student_name, marks
FROM (
    SELECT student_name, marks, MAX(marks) OVER () AS highest
    FROM demo_students
) AS scores
WHERE marks = highest;

-- 3. Summarize the class and compare departments.
SELECT COUNT(*) AS students, ROUND(AVG(marks), 2) AS average_marks
FROM demo_students;

SELECT department, COUNT(*) AS students, ROUND(AVG(marks), 2) AS average_marks
FROM demo_students
GROUP BY department
ORDER BY average_marks DESC, department;

-- 4. Try a correction and a deletion, then undo both.
START TRANSACTION;
UPDATE demo_students SET marks = 65 WHERE student_id = 4;
SELECT student_name, marks FROM demo_students WHERE student_id = 4;

DELETE FROM demo_students WHERE student_id = 5;
SELECT COUNT(*) AS remaining_students FROM demo_students;
ROLLBACK;

-- Expect five students and an average of 75 again.
SELECT COUNT(*) AS students, ROUND(AVG(marks), 2) AS average_marks
FROM demo_students;
