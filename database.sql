
-- Step 1: Create Database
CREATE DATABASE IF NOT EXISTS employee_db;

-- Step 2: Select Database
USE employee_db;

-- Step 3: Create Employees Table
CREATE TABLE IF NOT EXISTS employees (
    employee_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    email VARCHAR(100),
    department VARCHAR(50),
    salary INT,
    joining_date DATE
);

-- Step 4: Insert Sample Records
INSERT INTO employees
(name, email, department, salary, joining_date)
VALUES
('Rahul', 'rahul@gmail.com', 'IT', 45000, '2025-01-10'),
('Priya', 'priya@gmail.com', 'HR', 30000, '2025-02-15'),
('Amit', 'amit@gmail.com', 'IT', 55000, '2024-11-20'),
('Sneha', 'sneha@gmail.com', 'Finance', 40000, '2025-03-05'),
('Rohit', 'rohit@gmail.com', 'Marketing', 28000, '2025-04-12');

-- Step 5: Display Employees
SELECT * FROM employees;
