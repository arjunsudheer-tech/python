"""
Question 1: Basics of Functions
    1. Write a function called greet_user that takes a name as input and prints a greeting message like:
        "Hello, John! Welcome to Python Basics Course by Rathan Kumar."

    2. Create a function calculate_area that calculates and returns the area of a rectangle. It should take two arguments: length and width.
"""

def greet_user(name):
  print(f"Hello, {name}! Welcome to Python Basics Course by Rathan Kumar.")
greet_user('John')

def calculate_area(length,width):
  return length * width
area_rectangle = calculate_area(10,5)
print(f"Area of rectangle : {area_rectangle}")


"""
Question 2: Function Arguments
    1. Write a function print_person_details that takes three arguments: name, age, and city, and prints them in a formatted sentence like:
    "My name is John, I am 25 years old, and I live in New York."
"""
def print_person_details(name,age,city):
  print(f"My name is {name}, I am {age} years old, and I live in {city}.")
print_person_details('Arjun',25,'Trivandrum')


"""
Question 3:  Working with Built-in Functions
    1. Use the map() function to square all numbers in the list [1, 2, 3, 4, 5].
"""
numbers = [1,2,3,4,5]
square_numbers = map(lambda num: num ** 2 , numbers)
print(f"Squared list : {list(square_numbers)}")



"""
Question 4:  Lambda Functions
    1. Create a lambda function square that takes a number and returns its square.
    Test it with the number 8.
    2. Use a lambda function inside the map() function to convert a list of temperatures in Celsius to Fahrenheit:
        temps_in_celsius = [0, 20, 30, 40]
        Formula: F = C * 9/5 + 32
"""
square = lambda num: num ** 2
print('Square of 8 : ',square(8))

temps_in_celsius = [0, 20, 30, 40]
temps_in_fahrenheit = map(lambda c: c * 9/5 + 32 , temps_in_celsius)
print(f"Temperature in Fahrenheit : {list(temps_in_fahrenheit)}")
