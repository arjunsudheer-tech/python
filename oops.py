class Employee:

  company = 'Tech Solutions'

  def __init__(self,name,employee_id,salary):
    self.name = name
    self.employee_id = employee_id
    self.salary = salary

  def display_details(self):
    print(f'Company: {self.company}')
    print(f'Name: {self.name}')
    print(f'Employee id: {self.employee_id}')
    print(f'Salary: {self.salary}')

  @classmethod
  def change_company(cls,new_company):
    cls.company = new_company

  @staticmethod
  def is_salary_valid(salary):
    return salary > 0

class Developer(Employee):
  def __init__(self, name, employee_id, salary,programming_language):
    super().__init__(name, employee_id, salary)
    self.programming_language = programming_language

  def display_details(self):
    super().display_details()
    print('Role: Developer')
    print('Programming language: Python')

class Manager(Employee):
  def __init__(self, name, employee_id, salary,team_size):
    super().__init__(name, employee_id, salary)
    self.team_size = team_size

  def display_details(self):
    super().display_details()
    print('Role: Manager')
    print('Team Size: 4')

dev1 = Developer("Arjun", 101, 50000, "Python")
mgr1 = Manager("Rahul", 102, 75000, 8)

Employee.change_company('Google')

print("Salary validation:", Employee.is_salary_valid(dev1.salary))


employees = [dev1,mgr1]

for employee in employees:
  employee.display_details()