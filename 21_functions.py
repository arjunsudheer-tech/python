# Normal Functions
def greet():
  print('Hello World')
greet()


# Dynamic Functions
def add(a,b):
  sum = a + b
  return sum
result = add(10,20)
print(result)


# Dynamic Function Welcome
def greet(name='Guest'):
  print(f"Hello,Good Morning {name}")
greet('Arjun')


# In built and user defined function
# len , type , input , sum , round , 


# Lambda functions
double = lambda x: x * 2
print(double(5))

add = lambda a,b: a + b
print(add(5,2))

is_even = lambda num: num % 2 == 0
print(is_even(10))


# Map Function
numbers = [1,2,3,4,5]
doubled = map(lambda x: x * 2,numbers)
print(list(doubled))

fruits = ['apple','banana','blueberry']
upper_case = map(str.upper,fruits)
print(list(upper_case))


# args and kargs 

# args
def calculate_sum (*args):
  total = 0
  for num in args:
    total += num
  return total
total_sum = calculate_sum(10,20,30,40)
print(f"Total Sum : ",total_sum)


# kwargs
def student_details(**kwargs):
  for key,value in kwargs.items():
    print(f"{key}: {value}")
student_details(
    name="Arjun",
    age=25,
    course="MCA",
    city="Kerala"
)

print()

# args and kwargs
def employee_details(name,*args,**kwargs):
  print(f"Name : {name}")
  print('Skills: ')
  for skill in args:
    print(f"- {skill}")
  print('Additional Details: ')
  for key,value in kwargs.items():
    print(f"{key}: {value}")

employee_details(
    "Arjun",
    "Python",
    "Django",
    "SQL",
    age=25,
    role="Backend Developer"
)