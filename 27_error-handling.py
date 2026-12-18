# Single Exception
try:
  result = 10 / 0
  print(f"Result : {result}")
except ZeroDivisionError:
  print('Cannot divide by zero')


# Multiple Exception
try:
  num = int(input('Enter a number : '))
  result = 10 / num
  print(f"Result : {result}")
except ValueError:
  print('Enter a valid number and not a string')
except ZeroDivisionError:
  print('Cannot divide by zero')


# Exception with else (else executes only if the try block works without showing errors)
try:
  age = int(input('Enter the age : '))
except ValueError:
  print('Enter valid age and not a string')
else:
  if age >= 18:
    print('You are an adult')
  else:
    print('You are a minor')