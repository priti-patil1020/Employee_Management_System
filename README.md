# Employee Management System

## Project Overview
The Employee Management System is a simple application developed using Python and MySQL. It helps manage employee records by performing basic database operations.

## Technologies Used
- Python
- MySQL
- MySQL Connector

## Database Details
Database Name: `employee_db`

Table Name: `employees`

### Table Fields
- Employee ID (Primary Key)
- Name
- Email
- Department
- Salary
- Joining Date

## Features

1. Add a New Employee
2. Display All Employees
3. Search Employee by ID
4. Update Employee Salary
5. Delete an Employee
6. Filter Employees by Department
7. Find Employees Earning More Than ₹30,000
8. Find Employee with the Highest Salary
9. Count Employees Department-wise

## SQL Queries Implemented
- Display all employees.
- Find employees from a particular department.
- Find employees earning more than ₹30,000.
- Find the employee with the highest salary.
- Count employees department-wise.

## Project Structure

```text
Employee_Management_System/
│
├── main.py
├── db_connection.py
├── database.sql
└── README.md
```

## Installation and Setup

1. Install Python.
2. Install MySQL Server and MySQL Workbench.
3. Install MySQL Connector:

```bash
pip install mysql-connector-python
```

4. Create the MySQL database and table using `database.sql`.
5. Update the MySQL username and password in `db_connection.py`.
6. Run the Python application:

```bash
python main.py
```

## Conclusion

This project demonstrates Python and MySQL integration and basic CRUD operations (Create, Read, Update, Delete). It provides practical experience in database connectivity and SQL queries.
