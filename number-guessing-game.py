import random

def number_guessing_game():
  print('Welcome to the Number Guessing Game!')
  print('Computer. I have selected a number between 1 and 100. Try to guess it!')

  secret_number = random.randint(1,100)

  attempts = 0
  attempts_limit = 5

  while attempts < attempts_limit:
    try:
      guess = int(input('Enter the guess : '))

      attempts += 1

      if guess < secret_number:
        print('Hint: Too low! Try again!')
      elif guess > secret_number:
        print('Hint: Too high! Try again!')
      else:
        print(f'Congratulations! You guessed the right number in {attempts} attempts')
        break

    except ValueError:
      print('Enter a valid number')

  else:
    print('Game over! You have used all your attempts')
    print(f'The correct number was {secret_number}')


number_guessing_game()