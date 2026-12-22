class Laptop:
  category = 'Electronics'
  def __init__(self,brand,model,price):
    self.brand = brand
    self.model = model
    self.price = price

  def display_details(self):
    print(f'Laptop Brand: {self.brand}')
    print(f'Laptop Model: {self.model}')
    print(f'Laptop Price: {self.price}')
    print(f'Category : {Laptop.category}')

lap1 = Laptop('Dell','Inspiron',55000)
lap1.display_details()
print()
lap2 = Laptop('HP','Pavilion',65000)
lap2.display_details()