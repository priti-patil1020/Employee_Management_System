import mysql.connector
from db_connection import mydb

cursor = mydb.cursor()

print("===== Employee Management System =====")

def display_employees():
    cursor.execute("SELECT * FROM employees")

    records = cursor.fetchall()

    for row in records:
        print(row)


#display_employees()

print("Function called successfully!")

def add_employee():
    print("Add New Employee")

    name = input("Enter Employee Name: ")
    email = input("Enter Employee Email: ")
    department = input("Enter Department: ")
    salary = int(input("Enter Salary: "))
    joining_date = input("Enter Joining Date (YYYY-MM-DD): ")

    query = """
    INSERT INTO employees
    (name, email, department, salary, joining_date)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (name, email, department, salary, joining_date)

    cursor.execute(query, values)

    mydb.commit()

    print("Employee Added Successfully!")

#add_employee()

def search_employee():
    emp_id = int(input("Enter Employee ID: "))

    query = "SELECT * FROM employees WHERE employee_id = %s"

    cursor.execute(query, (emp_id,))

    record = cursor.fetchone()

    print(record)

#search_employee()

def update_salary():
    emp_id = int(input("Enter Employee ID: "))
    new_salary = int(input("Enter New Salary: "))

    query = "UPDATE employees SET salary = %s WHERE employee_id = %s"

    values = (new_salary, emp_id)

    cursor.execute(query, values)

    mydb.commit()

    print("Salary Updated Successfully!")

#update_salary()

def delete_employee():
    emp_id = int(input("Enter Employee ID to Delete: "))

    query = "DELETE FROM employees WHERE employee_id = %s"

    cursor.execute(query, (emp_id,))

    mydb.commit()

    print("Employee Deleted Successfully!")

#delete_employee()

#display_employees()

def filter_department():
    dept = input("Enter Department: ")

    query = "SELECT * FROM employees WHERE department = %s"

    cursor.execute(query, (dept,))

    records = cursor.fetchall()

    for row in records:
        print(row)

#filter_department()

def high_salary_employees():
    query = "SELECT * FROM employees WHERE salary > 30000"

    cursor.execute(query)

    records = cursor.fetchall()

    for row in records:
        print(row)

#high_salary_employees()

#display_employees()

def highest_salary_employee():
    query = "SELECT * FROM employees ORDER BY salary DESC LIMIT 1"

    cursor.execute(query)

    record = cursor.fetchone()

    print(record)

#highest_salary_employee()

def count_department():
    query = """
    SELECT department, COUNT(*)
    FROM employees
    GROUP BY department
    """

    cursor.execute(query)

    records = cursor.fetchall()

    for row in records:
        print(row)

#count_department()

print("\n===== EMPLOYEE MANAGEMENT MENU =====")
print("1. Add Employee")
print("2. Display All Employees")
print("3. Search Employee")
print("4. Update Employee Salary")
print("5. Delete Employee")
print("6. Filter by Department")
print("7. High Salary Employees")
print("8. Highest Salary Employee")
print("9. Department-wise Employee Count")
print("10. Exit")

choice = int(input("Enter your choice (1-10): "))
if choice == 1:
    add_employee()

elif choice == 2:
    display_employees()

elif choice == 3:
    search_employee()

elif choice == 4:
    update_salary()

elif choice == 5:
    delete_employee()

elif choice == 6:
    filter_department()

elif choice == 7:
    high_salary_employees()

elif choice == 8:
    highest_salary_employee()

elif choice == 9:
    count_department()

elif choice == 10:
    print("Exiting...")
    exit()