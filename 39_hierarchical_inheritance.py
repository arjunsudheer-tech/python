class Animal:
  def eat(self):
    print('Animal is Eating')

class Dog(Animal):
  def bark(self):
    print('Dog is barking')

class Cat(Animal):
  def meow(self):
    print('Cat is meowing')

d1 = Dog()
c1 = Cat()

d1.eat()
d1.bark()

print()

c1.eat()
c1.meow()