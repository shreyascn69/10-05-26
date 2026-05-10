# -- MySQL Program Example (Student Database)

# CREATE DATABASE college_db;

# USE college_db;

# CREATE TABLE students (
#     id INT PRIMARY KEY AUTO_INCREMENT,
#     name VARCHAR(50),
#     age INT,
#     department VARCHAR(50),
#     marks INT
# );

# INSERT INTO students(name, age, department, marks)
# VALUES
# ('Rahul', 20, 'CSE', 85),
# ('Sneha', 21, 'ISE', 90),
# ('Arjun', 22, 'ECE', 78),
# ('Priya', 20, 'CSE', 88),
# ('Kiran', 23, 'MECH', 67);

# SELECT * FROM students;

# SELECT name, marks
# FROM students
# WHERE marks > 80;

# UPDATE students
# SET marks = 92
# WHERE name = 'Rahul';

# DELETE FROM students
# WHERE name = 'Kiran';

# SELECT * FROM students;

# ALTER TABLE students
# ADD email VARCHAR(100);

# UPDATE students
# SET email = 'rahul@gmail.com'
# WHERE id = 1;

# SELECT department, AVG(marks) AS average_marks
# FROM students
# GROUP BY department;

# SELECT * FROM students
# ORDER BY marks DESC;

# DROP TABLE students;