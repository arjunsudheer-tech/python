"""
Question 1: Temperature Check
    1. Write a program that takes the current temperature as input from the user. Based on the temperature, print:
        * "It's freezing!" if the temperature is below 0°C.
        * "It's cold." if the temperature is between 0°C and 15°C (inclusive).
        * "It's warm." if the temperature is between 16°C and 30°C (inclusive).
        * "It's hot!" if the temperature is above 30°C.

        Note: Research about multiple conditions in if statements and then try.
"""
temperature = float(input('Enter the temperature in Celsius : '))
if temperature < 0:
  print("It's freezing!")
elif temperature >= 0 and temperature <= 15:
  print("It's cold.")
elif temperature >= 16 and temperature <= 30:
  print("It's warm.")
else:
  print("It's hot!")



"""
Question 2: For Loop
    2.  Write a program to print all the numbers from 1 to 20. 
        For numbers divisible by 3, print "Fizz" instead of the number, 
        and for numbers divisible by 5, print "Buzz." 
        If a number is divisible by both, print "FizzBuzz."
"""
for number in range (1,21):
  if number % 3 == 0 and number % 5 == 0:
    print('FizzBuzz')
  elif number % 3 == 0:
    print('Fizz')
  elif number % 5 == 0:
    print('Buzz')
  else:
    print(number)



"""
Question 3: For Loop
    3.  Write a program to calculate the factorial of a given number using a for loop.
        (Hint: Factorial of 5 is 5 × 4 × 3 × 2 × 1 = 120.)
"""
num = int(input('Enter the number : '))
fact = 1
for i in range (1,num+1):
  fact = fact * i

print(f"Factorial of {num} : {fact}")



"""
Question 4: While Loop
    4.  Create a program that repeatedly asks the user to guess a secret number (you can hard-code the secret number).
    The program should stop when the user guesses the number correctly.
    (Optional: Add a limit to the number of guesses. If the limit exceeds, print "Oops! Better luck next time.")
"""
secret_number = 9

guesses = 0
guess_limit = 3

while guesses < guess_limit:
  guess = int(input('Guess the secret number : '))
  guesses += 1

  if guess == secret_number:
    print('Congrats you have guessed the number correctly.')
    break
  else:
    print('Incorrect guess. Try again!')

if guesses == guess_limit and guess != secret_number:
  print('Better luck next time')



"""
Question 5: Nested For Loop
    5.  Write a program to print the following pattern using nested for loops:
    
        *
        **
        ***

    Hints: 
        -Use an outer loop to control the rows (3 rows in this case).
        -Use an inner loop to print * in each row, where the number of stars is equal to the row number.
"""
for i in range (1,4):
  for j in range (i):
    print('* ',end=' ')
  print()