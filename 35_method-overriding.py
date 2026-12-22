class Employee:
  def calculate_salary(self):
    print('Calculating employee salary')

class Developer(Employee):
  def calculate_salary(self):
    super().calculate_salary()
    print('Calculating developer salary')

d1 = Developer()
d1.calculate_salary()