class Employee:
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

employees = [
    Employee("John", 25, 30000),
    Employee("Bob", 28, 40000),
    Employee("Alice", 34, 60000),
    Employee("David", 30, 50000)
    ]

filtered = list()

for e in employees:
    if e.age > 30:
        filtered.append(e)

print(filtered[0].__dict__)

result = list(filter(lambda e: e.age > 30, employees))
print(result[0].__dict__)

resultN = [e for e in employees if e.age >= 30]
# print(resultN[0].__dict__)
# print(resultN[1].__dict__)
for r in resultN:
    print(r.__dict__)