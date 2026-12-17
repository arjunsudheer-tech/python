# Break
for number in range(1,10):
  if number == 5:
    print(f"The number is {number} and stopping the loop")
    break
  print(number)
print('Stopped')

# Continue 
for number in range(1,10):
  if number % 2 == 0:
    continue
  print(number)

# Pass
for number in range(1,5):
  if number == 3:
    pass
  else:
    print(number)