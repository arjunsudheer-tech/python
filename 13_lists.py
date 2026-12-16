# Creating list
my_list = [1,2,'Arjun',3,'Karthik']
print(my_list)

# Add element to list
my_list.append('Anitha')
print(my_list)

my_list.extend([4,'Sudheer'])
print(my_list)

#Insert element at specific position
my_list.insert(2,9)
print(my_list)

# Remove item from list
my_list.remove('Arjun')
print(my_list)

popped_element = my_list.pop(2)
print(popped_element)
print(my_list)

del my_list[2]
print(my_list)


# Update element in list
my_list[1] = 8
print(my_list)

# Access element
print(my_list[3])
print(my_list[-1])

# Slice elements
print(my_list[2:6])

# Length of List 
print(my_list)
print(len(my_list))

# Element exist in list
print('Karthik' in my_list)
print('Arjun' in my_list)