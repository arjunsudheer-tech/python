"""
Question 1: Check Data Available or Not
    1. Write Python code to:
        * Create a list, tuple, dictionary, and set. Check if the value "Python" exists in each of these data types and print the results.
"""

course_list = ['Python','JavaScript','C++','Java']
course_tuple = ('Python','JavaScript','C++','Java')
course_set = {'Python','JavaScript','C++','Java'}
course_dictionary = {
  'course1': 'Python',
  'course2': 'JavaScript',
  'course3': 'C++',
  'course4': 'Java'
}

print('Python' in course_list)
print('Python' in course_tuple)
print('Python' in course_set)
print('Python' in course_dictionary.values())




"""
Question 2: Operations on Data Types
    * Create a list, tuple, dictionary, and set. Perform the following operations:
        * List: Add and remove elements and print the final result.
        * Tuple: Print the tuple's last 3 values, the tuple except for the first two values, and the range of index 2 to 5.
        * Dictionary: Add a new key-value pair and print the keys and values separately using dictionary methods.
        * Set: Add a new element and remove one, then print the final result.
        * Print the length of the list, tuple, and set.
"""

my_list = [10,20,30]
my_list.append(40)
print(my_list)
my_list.remove(30)
print(my_list)

my_tuple = (1,2,3,4,5,6,7)
print(my_tuple[-3:])
print(my_tuple[2:])
print(my_tuple[2:6])

my_dict = {
  'a': 1,
  'b': 2,
  'c': 3
}

my_dict['d'] = 4
print('Keys : ',my_dict.keys())
print('Values : ',my_dict.values())


my_set = {1,2,3,4}
my_set.add(5)
print(my_set)
my_set.discard(2)
print('Final set : ',my_set)


print('Length of list : ',len(my_list))
print('Length of tuple : ',len(my_tuple))
print('Length of set : ',len(my_set))



"""
Question 3: Concatenation of Collection Data Types:
    * Create two lists, two tuples, and two dictionaries. Perform the following:
        * Concatenate both lists and tuples using the + operator.
        * Merge two dictionaries using the .update() method (Research the dict.update() function and then do it).
"""

list1 = [1,2,3,4]
list2 = [5,6,7,8]
combined_list = list1 + list2
print('Combined List : ',combined_list)

tuple1 = (1,2,3,4)
tuple2 = (5,6,7,8)
combined_tuple = tuple1 + tuple2
print('Combined tuple : ',combined_tuple)

dict1 = {'a': 1,'b': 2,'c': 3}
dict2 = {'d': 4,'e': 5,'f': 6}
dict1.update(dict2)
print('Combined dictionary : ',dict1)

"""
Question 4: Union, Intersection, Difference (for Sets):
    * Create two sets of numbers. Perform:
        * Union of both sets.
        * Intersection of both sets.
        * Difference between the first and second set.
"""

set1 = {1,2,3,4}
set2 = {3,4,5,6}

print('Union of 2 sets : ',set1 | set2)
print('Intersection of 2 sets : ',set1 & set2)
print('Difference of 2 sets : ',set1 - set2)