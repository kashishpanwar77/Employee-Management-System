import os

FILE_NAME = os.path.join(
    os.path.dirname(__file__),
    "employee.txt"
)

employees = {}

def load_employee():
    try:
        with open(FILE_NAME,"r") as file:
            for line in file:
                employee = line.strip().split(",")
                emp_id = int(employee[0])
                employees[emp_id] = {
                    "Name": employee[1],
                    "Department": employee[2],
                    "Salary": int(employee[3])
                }
    except FileNotFoundError:
        pass
                


def save_employee():
    with open (FILE_NAME, "w") as file:
        for emp_id, details in employees.items():
            file.write(f"{emp_id},{details['Name']},{details['Department']},{details['Salary']}\n")


def add_employee():
    try:
        emp_id = int(input("Enter your id:"))
    except ValueError:
        print("Please enter a valid number!")
        return
    
    if emp_id in employees:
            print("Employee already exists....")
    else:
        name = input("Enter your name:")
        department = input("Enter your department:")
        salary = int(input("Enter your salary:"))
        employees[emp_id] = {
            "Name" : name,
            "Department" : department,
            "Salary" : salary
              }
        print("Employee Added Successfully!")
        save_employee()


def view_employee():
    if not employees:
        print("No employees found!")
        return 
    
    for emp_id, details in employees.items():
        print("\nEmployee id:",emp_id)
        print("Name:",details["Name"])
        print("Department:",details["Department"])
        print("Salary:",details["Salary"])

def search_employee():
    try:
        search_id = int(input("Enter your employee id:"))
    except ValueError:
        print("Please enter a valid number!")
        return
    if search_id in employees:
        print("Employee found!")
        details = employees[search_id]
        print("Employee ID:", search_id)
        print("Name:", details["Name"])
        print("Department:", details["Department"])
        print("Salary:", details["Salary"])
    else:
        print("No employee found with this id!")


def update_salary():
    try:
        update_id = int(input("Enter employee id:"))
    except ValueError:
        print("Please enter a valid number!")
        return
    if update_id not in employees:
        print("No employee found with such ID.")
    else:
        new_salary = int(input("Enter new salary:"))
        employees[update_id]["Salary"] = new_salary
        print("Salary updated succesfully!")
        save_employee()

def delete_employee():
    try:
        delete_id = int(input("Enter id to delete employee:"))
    except ValueError:
        print("Please enter a valid number!")
        return
    if delete_id not in employees:
        print("No employee found with this Id.")
    else:
        del employees[delete_id]
        save_employee()
        print("Employee deleted succesfully!")

load_employee()

def count_employees():
    (len(employees))
    print(f"Total employees:{len(employees)}")
     

def highest_salary():
    if not employees:
        print("No employee found!")
        return
    else:
        highest_id = None
        highest_salary = 0
        for emp_id, details in employees.items():
            if details["Salary"] > highest_salary:
                highest_salary = details["Salary"]
                highest_id = emp_id

        details = employees[highest_id]
        print("\nHighest Salary Employee")
        print("Employee ID:", highest_id)
        print("Name:", details["Name"])
        print("Department:", details["Department"])
        print("Salary:", details["Salary"])       
    

while True:
    print("===== EMPLOYEE MANAGEMENT SYSTEM ====")
    print("1.Add Employee\n 2. View EMployees\n 3.Search Employee\n 4.Update Salary\n 5.Delete Employee\n 6.Count Employees\n 7.Highest Salary\n 8.Exit")
    try:
        choice = int(input("Enter your choice:"))
    except ValueError:
        print("Please enter a number.")
        continue

    if choice == 1:
        add_employee()

    elif choice == 2:
        view_employee()

    elif choice == 3:
        search_employee()

    elif choice == 4:
        update_salary()

    elif choice == 5:
        delete_employee()

    elif choice == 6:
        count_employees()

    elif choice == 7:
        highest_salary()

    elif choice == 8:
        print("Exitig program......")
        break
    else:
        print("Invalid choice!!")

