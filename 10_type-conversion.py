# String to Integer
birth_year = input('Enter your birth year : ')
birth_year = int(birth_year)
present_year = 2026
age = present_year - birth_year
print(f"You are {age} years old")

# String to Float
price = input('Enter the price of the product : ')
price = float(price)
tax = 0.1
total_price = price + (price * tax)
print(f"Price after tax {total_price}")

# Tuple to List
fruits = ('Apple','Orange','Banana')
fruits_list = list(fruits)
print(fruits_list)

# List to Tuple
languages = ['Python','JavaScript','Java']
languages_tuple = tuple(languages)
print(languages_tuple)

# Number to String
age = 25
message = 'You are ' + str(age) + ' years old.'
print(message)

# Boolean to Integer
is_eligible = True
print(int(is_eligible))