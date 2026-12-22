class Student:
  school = 'ABC School'

  def __init__(self,name,marks):
    self.name = name
    self.marks = marks

  def display_details(self):
    print(f'Name : {self.name}')
    print(f'Marks : {self.marks}')
    print(f'School Name : {Student.school}')

  @classmethod
  def change_school(cls,new_school):
    cls.school = new_school

  @staticmethod
  def is_pass(marks):
    return marks >= 40

s1 = Student('Arjun',75)

s1.display_details()

# Call Static Method
print('Passed : ',Student.is_pass(s1.marks))

Student.change_school('Loyola School')

print('\nAfter changing School:')
s1.display_details()