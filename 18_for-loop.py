for i in range (1,6):
  print(i)

fruits = ['banana','orange','apple','mango']
for fruit in fruits:
  print(fruit)

word = 'Python'
for char in word:
  print(char)

my_dict = {
  'name': 'Arjun',
  'age': 25,
  'city': 'Trivandrum'
}

for key in my_dict:
  print(key)

for value in my_dict.values():
  print(value)

for key,value in my_dict.items():
  print(f"{key}: {value}")