# Tuple

fruits = ('apple','orange','mango','banana','blueberry')
print(fruits)

# Accessing tuple elements
print(fruits[0])
print(fruits[-1])
print(fruits[1:])
print(fruits[:])
print(fruits[:4])


# Concatenation
tuple1 = (1,2,3)
tuple2 = (4,5,6)
combined_tuple = tuple1 + tuple2
print(combined_tuple)

repeat = (1,2) * 4
print(repeat)

# Membership
print(1 in tuple1)
print(5 in tuple2)
print(9 in tuple1)

# Count elements
words = ('hello','good','morning','hello')
print(words.count('hello'))

# Single element tuple
single_element = (2)
print(single_element)
print(type(single_element))

single_element = (2 , )
print(single_element)

# Length and operations
print(len(words))

nos = (1,2,3,4)
print(max(nos))
print(min(nos))
print(sum(nos))