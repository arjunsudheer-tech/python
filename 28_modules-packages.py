from utilities import math_operations , string_operations
import math 
import random
from datetime import datetime
import time 
import os
import sys
import json

# MODULES
add_result = math_operations.add(10,20)
print(add_result)

multiply_result = math_operations.mul(10,2)
print(multiply_result)


# PACKAGES
product_name = 'Shirt'
uppercase_prod_name = string_operations.to_uppercase(product_name)
lowercase_prod_name = string_operations.to_lowercase(product_name)
print(uppercase_prod_name)
print(lowercase_prod_name)


# BUILT IN MODULES
print(math.sqrt(25))
print(math.pi)

print(random.randint(1,10))
print(random.choice(['banana','apple','orange']))

now = datetime.now()
print(now)

print('Wait for 3 seconds')
time.sleep(3)
print('Done')

print(os.getcwd())

print(sys.version)

data = {
  'name': 'Arjun',
  'age': 25
}
json_string = json.dumps(data)
print(type(json_string))
print(json_string)