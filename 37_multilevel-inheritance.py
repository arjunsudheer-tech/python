class Vehicle:
  def vehicle_type(self):
    print('This is a vehicle')

class Car(Vehicle):
  def car_brand(self):
    print('Brand: BMW')

class ElectricCar(Car):
  def battery_capacity(self):
    print('Battery: 80kWh')

e1 = ElectricCar()
e1.vehicle_type()
e1.car_brand()
e1.battery_capacity()