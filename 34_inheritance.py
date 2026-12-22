# Inheritance without constructor
class Vehicle:
  def start(self):
    print('Vehicle is starting')

class Car(Vehicle):
  def drive(self):
    print('Car is moving')

c1 = Car()
c1.start()
c1.drive()

print()

# Inheritance with constructor
class Person:
  def __init__(self,name,age):
    self.name = name
    self.age = age

  def display_person(self):
    print(f'Name: {self.name}')
    print(f'Age: {self.age}')

class Student(Person):
  def __init__(self, name, age, course):
    super().__init__(name,age)
    self.course = course

  def display_student(self):
    super().display_person()
    print(f'Course: {self.course}')

std = Student('Arjun',25,'MCA')
std.display_student()