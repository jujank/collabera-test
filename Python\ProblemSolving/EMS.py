class Department:

    def __init__(self, id, dept_name):
        self.id = id
        self.dept_name = dept_name

    # getters
    def get_id(self):
        return self.id

    def get_dept_name(self):
        return self.dept_name

    # setters
    def set_id(self, id):
        self.id = id

    def set_dept_name(self, dept_name):
        self.dept_name = dept_name


class Employee:

    def __init__(self, id, name, salary, dept):
        self.id = id
        self.name = name
        self.salary = salary
        self.dept = dept

    # getters
    def get_id(self):
        return self.id

    def get_name(self):
        return self.name

    def get_salary(self):
        return self.salary

    def get_department(self):
        return self.dept

    # setters
    def set_id(self, id):
        self.id = id

    def set_name(self, name):
        self.name = name

    def set_salary(self, salary):
        self.salary = salary

    def set_department(self, dept):
        self.dept = dept

    def __str__(self):
        return f"Department: {self.dept.get_dept_name()}"


class EMS:

    @staticmethod
    def populate(emp_list):

        e1 = Employee(1, "John", 50000, Department(1, "HR"))
        e2 = Employee(2, "Jane", 60000, Department(2, "IT"))
        e3 = Employee(3, "Bob", 55000, Department(3, "Finance"))

        emp_list.append(e1)
        emp_list.append(e2)
        emp_list.append(e3)

    @staticmethod
    def confirm_employee(emp_list, emp_id):
        for emp in emp_list:
            if emp.get_id() == emp_id:
                print("\nEmployee Found:")
                print("Name:", emp.get_name())
                print("Salary:", emp.get_salary())
                print("Department:", emp.get_department().get_dept_name())
            else:
                return "Employee not found"
            
    @staticmethod
    def display_all_employees(emp_list):

        for emp in emp_list:
            print("ID:", emp.get_id())
            print("Name:", emp.get_name())
            print("Salary:", emp.get_salary())
            print("Department Name:", emp.get_department().get_dept_name())
            print()

    @staticmethod
    def delete_employee(emp_list, emp):

        if emp in emp_list:
            emp_list.remove(emp)

    @staticmethod
    def modify_employee(emp_list, emp_id):
        emp = EMS.confirm_employee(emp_list, emp_id)
        modify_option = int(input("What do you want to modify?"))
        print("\n1 - Name")
        print("\n2 - Salary")
        print("\n3 - Department")
        match modify_option:
            case 1:
                new_name = input("What is the new name for employee {emp_id}? ")
                confirm = input("Confirm change? Y or N ")
                if confirm == 'Y':
                    
        


# main
print("Welcome to Employee Management System")
print("Choose your option:")
print("1 - VIEW" 
"\n2 - MODIFY" \
"\n3 - ADD" \
"\n4 - DELETE\n")

option = int(input("Choose your option (1-4): "))
match option:
    case 1:
        EMS.display_all_employees(emp_list)
    case 2:
        password = input("Enter password: ")
        if password == '1234':
            EMS.modify_employee(emp_list)
    case 3:
        print()
    case 4:
        print()


emp_list = []

EMS.populate(emp_list)

EMS.display_all_employees(emp_list)