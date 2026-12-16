# Integer
num = 10
print(type(num))

# Floating point number
num2 = 10.5
print(type(num2))

# String
name = 'Arjun'
print(type(name))

# Boolean
isAvailable = True
print(type(isAvailable))

# Lists
fruits = ['banana','apple','orange']
print(fruits)

fruits[1] = 'lemon'
print(fruits)
print(type(fruits))

# Tuple
sports = ('cricket','football','basketball')
print(sports)
print(type(sports))

""" This would result in a error because unlike lists , tuple is immutable the value cannot be changed after creating it 

sports[1] = 'soccer'
print(sports)

"""

# Dictionary
personal_details = {
  'name': 'Arjun S',
  'age': 25
}
print(personal_details)
print(type(personal_details))

# Sets
names_set = {'Arjun','Karthik','Akhil',1,'Arjun',2,1}
print(names_set)
print(type(names_set))