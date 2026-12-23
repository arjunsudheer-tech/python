from abc import ABC,abstractmethod

class Vehicle(ABC):
  @abstractmethod
  def start(self):
    pass

  # Vehicle is an abstract class and start() is an abstract method , pass means we havent implemented the method here

class Car(Vehicle):
  def start(self):
    print("Car starts with a push button")

class Bike(Vehicle):
  def start(self):
    print("Bike starts with a self-start button")


car1 = Car()
bike1 = Bike()

car1.start()
bike1.start()