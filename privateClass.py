class Employee:
    emp_name = ""
    __salary = 0
    yearOfExp = 0

    def __init__(self, emp_name, yearOfExp):
        self.emp_name = emp_name
        self.yearOfExp = yearOfExp

    def getSalary(self):
        return self.__salary

    def setSalary(self, salary):
        self.__salary = salary

emp = Employee("Vignesh", 6)
emp.setSalary(50000)
emp.__salary = 60000

print(emp.getSalary())
print(emp.__dict__)