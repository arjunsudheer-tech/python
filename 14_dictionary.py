# Create dictionary
my_dict = {
  'name': 'Arjun',
  'age': 25
}
print(my_dict)

# Access values
print(my_dict['name'])
print(my_dict['age'])
print(my_dict.get('country','Not Found'))

# Update value
my_dict['age'] = 26
print(my_dict)

# Add element
my_dict['city'] = 'Trivandrum'
print(my_dict)


# Pop and del elements
popped_element = my_dict.pop('city')
print(popped_element)
print(my_dict)

del my_dict['age']
print(my_dict)

# Add multiple elements to dictionary
my_dict.update({'age': 25 , 'country': 'India'})
print(my_dict)

# Iterate through dictionary
for key,value in my_dict.items():
  print(f"{key}: {value}")