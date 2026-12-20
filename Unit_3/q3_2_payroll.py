# Name: Anshika Gupta | Roll No: RU-25-10238 | Unit: 3 | Question: 3.2
# University Employee & Payroll System (Inheritance + Polymorphism)

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id, self.name = emp_id, name
        self.department, self.base_salary = department, base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id:<6}{self.name:<12}{self.department:<10}{type(self).__name__:<18}{self.calculate_salary():>10.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary * (1 + (self.hra + self.da) / 100) + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours = hourly_rate, hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, stipend)
        self.attendance = attendance            # percentage

    def calculate_salary(self):
        return self.base_salary * (self.attendance / 100)

staff = [
    FullTimeEmployee(101, "Rahul", "CSE", 50000, 20, 30, 5000),
    FullTimeEmployee(102, "Neha", "Maths", 45000, 20, 25, 3000),
    PartTimeEmployee(201, "Amit", "Physics", 800, 60),
    PartTimeEmployee(202, "Sana", "CSE", 750, 45),
    Intern(301, "Pooja", "CSE", 12000, 90),
    Intern(302, "Karan", "ECE", 10000, 75),
]

print("\n========== MONTHLY PAYROLL REPORT ==========")
print(f"{'ID':<6}{'Name':<12}{'Dept':<10}{'Type':<18}{'Salary':>10}")
print("-" * 56)
total = 0
for e in staff:                  # polymorphism: same call, different behaviour
    e.display_info()
    total += e.calculate_salary()
print("-" * 56)
print(f"{'Total expenditure':<46}{total:>10.2f}")
