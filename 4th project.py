class Employee:
    def __init__(self, emp_id, name, basic_salary):
        self.emp_id = emp_id
        self.name = name
        self.basic_salary = basic_salary

    def calculate_salary(self):
        hra = 0.20 * self.basic_salary
        da = 0.10 * self.basic_salary
        gross_salary = self.basic_salary + hra + da
        return gross_salary
    
    def display(self):
        print("\nEmployee Details.")
        print("emp_id:", self.emp_id)
        print("name:", self.name)
        print("basic_salary:", self.basic_salary)
        print(f"gross_salary:", self.calculate_salary())
        print("-" * 20)


class EmployeePayrollSystem:
    def __init__(self): 
        self.employees = []

    def add_employee(self):
        emp_id = int(input("enter employee id:"))
        name = input("enter employee name:")
        basic_salary = float(input("enter basic salary:"))
        employee = Employee(emp_id, name, basic_salary)
        self.employees.append(employee) 
        print("employee added sucessfully.")

    def display_employees(self):
        if len(self.employees) == 0:
            print("no employee records found.")
        else:
            for employee in self.employees:
                employee.display()
                
    def search_employee(self):
        emp_id = int(input("enter employee id to search:"))
        for employee in self.employees:
            if employee.emp_id == emp_id:
                employee.display()
            else:
                print("employee not found.") 

    def update_salary(self):
        emp_id = int(input("enter employee id to update salary:"))
        for employee in self.employees:
            if employee.emp_id == emp_id:
                new_salary = float(input("enter new salary to update salary:"))
                employee.basic_Salary = new_salary 
                print("salary updated sucessfully.")
            else:
                print("employee not found.")

    def delete_employee(self):
        emp_id = int(input("enter employee id to delete employee:"))
        for employee in self.employees:
            if employee.emp_id == emp_id:
                self.employees.remove(employee)
                print("employee deleted sucessfully.")
            else: 
                print("employee not found.") 

eps = EmployeePayrollSystem()

while True:

    print("--------EMPLOYEE PAYROLL SYSTEM---------")
    print("1. add employee")
    print("2. display employees") 
    print("3. search employee") 
    print("4. update salary")
    print("5. delete employee")
    print("6. exit")

    choice = (input("enter your choice:"))

    if choice == "1":
        eps.add_employee()

    elif choice == "2":
        eps.display_employees()

    elif choice == "3": 
        eps.search_employee()

    elif choice == "4":
        eps.update_salary()

    elif choice == "5":
        eps.delete_employee()

    elif choice == "6":
        print("Thank you")
        break

    else:
        print("invalid choice , please try again.")


