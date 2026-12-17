age = 25
if age < 18:
  print('You are not an adult')
elif age == 18:
  print('You are just an adult')
else:
  print('You are an adult')


number = 10
if number > 0:
  print('Positive')
elif number < 0:
  print('Negative')
else:
  print('Zero')


score = 35
if score >= 40:
  print('Passed')
  if score >= 90:
    print('Grade A')
  elif score >= 75:
    print('Grade B')
  elif score >= 60:
    print('Grade C')
  else:
    print('Grade D')
else:
  print('Failed')