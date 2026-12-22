class Employee:
  company = 'TCS'

  def __init__(self,name,salary):
    self.name = name
    self.salary = salary

  @classmethod
  def change_company(cls,new_company):
    cls.company = new_company

e1 = Employee('Arjun',45000)
e2 = Employee('Jacob',30000)

print('Before Changing:')
print(e1.company)
print(e2.company)

Employee.change_company('Google')

print("\nAfter Changing:")
print(e1.company)
print(e2.company)

