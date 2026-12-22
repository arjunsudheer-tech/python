# Object Methods / Instance Methods
class Student:
  school = 'Loyola School'
  def __init__(self,name,age):
    self.name = name
    self.age = age

  def display(self):
    print(f'Name: {self.name}')
    print(f'Age: {self.age}')
    print(f'School: {Student.school}')

st1 = Student('Rohan',25)
st1.display()
print()
st2 = Student('David',23)
st2.display()