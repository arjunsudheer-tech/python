# Sets 
my_set = {1,2,3,'Apple','Banana',False}
print(my_set)

duplicate_list = [1,2,3,1,2,4,1]
new_set = set(duplicate_list)
print(new_set)

# Add element
my_set.add('Arjun')
print(my_set)

# Remove element
my_set.remove(False)
print(my_set)

my_set.discard('Ronaldo')
print(my_set)

# Set Operations 
# UNION
set1 = {1,2,3}
set2 = {3,4,5}
union_set = set1 | set2
print(union_set)

# INTERSECTION
intersection_set = set1 & set2
print(intersection_set)

# DIFFERENCE
difference_set = set1 - set2
print(difference_set)