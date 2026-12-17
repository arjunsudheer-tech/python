"""
Question 1: Writing Python Code and Comments
    1.  Write Python code to:
        *  Assign your name to a variable called my_name
        *  Print a message saying, "Hello, [your_name]!" using the variable.

    2.  Add single-line and multi-line comments to explain each line of your code.
"""

# The first line assigns the value to a variable
my_name = 'Arjun Sudheer'
""" 
  The second line is used to print the above assigned variable to the user
"""
print(f'Hello, {my_name}')




"""
Question 2: Working with Variables and Data Types
    1.  Create variables for the following:
        *   Your full name as a string.
        *   Your age as an integer.
        *   Your height in meters as a float.
        *   A boolean variable indicating whether you are a student or not.

    2.  Print the values of each variable.
    3.  Use the type() function to print the data type of each variable.
"""

full_name = 'Arjun Sudheer'
age = 25
height = 1.68
isStudent = False

print(full_name)
print(type(full_name))
print(age)
print(type(age))
print(height)
print(type(height))
print(isStudent)
print(type(isStudent))



"""
Question 3: Playing with Lists, Tuples, Dictionaries, and Sets
    1.  Create:
        *   A list of 5 of your favorite foods.
        *   A tuple of 3 of your hobbies.
        *   A dictionary with your name, age, and city as key-value pairs.
        *   A set of 5 unique numbers.

    2.  Print each collection and explain the difference between them in comments.
"""

favorite_food = ['Chicken Biriyani','Mandhi','Porotta and Chicken Fry','Noodles','Shawayya']
hobbies = ('Gym','Listening to Music','Coding')
person = {
  'name': 'Arjun',
  'age': 25,
  'city': 'Trivandrum'
}
numbers = {1,2,3,4,5}

print(favorite_food)
print(hobbies)
print(person)
print(numbers)

"""
List , Set , Dictionary are mutable means once the values are created they can be updated whereas tuple is immutable which means the values cannot be updated . Dictionary store key value pairs . Set contains only unique items
"""


"""
Question 4: Basic Arithmetic Operations and Logical Conditions
    1.  Create two variables, x and y, and assign them the values 15 and 4, respectively.
    2.  Perform the following operations and print the results:
        *   Addition
        *   Subtraction
        *   Multiplication
        *   Division
        *   Modulo
    3.  Write a condition to check if:
        *   x is greater than y and y is even. Print a message if the condition is true.
        *   x is less than 20 or y is less than 5. Print a message if the condition is true.
"""

x = 15
y = 4

print(x + y)
print(x - y)
print(x * y)
print(x / y)
print(x % y)

if x > y and y % 2 == 0:
  print('x is greater than y and y is even')

if x < 20 or y < 5:
  print('x is less than 20 or y is less than 5')


"""
Question 5: User Input, Concatenation, and Type Conversion
    1.  Use the input() function to ask the user for:
        *   Their first name
        *   Their favorite number
    2.  Add 5 to their favorite number.
    3.  Print a message that says:
        *   "Hello [first_name]! Your favorite number plus 5 is [result]."
"""

first_name = input('Enter first name : ')
favorite_number = int(input('Enter favorite number : '))
result = favorite_number + 5
print(f'Hello {first_name}! Your favorite number plus 5 is {result}')