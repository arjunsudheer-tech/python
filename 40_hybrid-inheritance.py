class Person:
  def show_p(self):
    print('Class Person')

class Student(Person):
  def show_s(self):
    print('Class Student')

class Employee(Person):
  def show_e(self):
    print('Class Employee')

class TeachingAssistant(Student, Employee):
  def show_t(self):
    print('Class Teaching Assistant')

obj = TeachingAssistant()
obj.show_p()
obj.show_s()
obj.show_e()
obj.show_t()