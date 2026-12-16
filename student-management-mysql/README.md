# Student Management System · MySQL

Which students need extra help? This one-table demo uses five fictional records to show how a teacher can check results, compare departments and correct a score.

[View the SQL script](students.sql)

## Run in MySQL Workbench

1. Open a fresh connection to MySQL 8.0.16 or later with default autocommit enabled.
2. Double-click a practice schema to select it. If you need one, run `CREATE DATABASE IF NOT EXISTS student_practice;` followed by `USE student_practice;`.
3. Open **students.sql** and run the whole script. Click through the result tabs.

The script recreates a temporary table called `demo_students` each time. It disappears when you disconnect.

## What to look for

| Question | Expected answer | SQL used |
| --- | --- | --- |
| Who scored below 40? | Arjun, 35 | CASE |
| Who scored highest? | Priya, 92 | MAX with OVER |
| What is the class average? | 75.00 | AVG |
| How do departments compare? | CSE 88.50, ECE 81.50, IT 35.00 | GROUP BY |

## Try a correction

The script changes Arjun's score to 65 and removes Sneha's row. The count drops to four. Then `ROLLBACK` undoes both changes, so the last result shows five students and an average of 75 again.

To explore ties, change Sneha's starting score from 88 to 92 and rerun the script. Both Priya and Sneha should appear in the top scorers result.
