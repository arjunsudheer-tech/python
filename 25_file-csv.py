# Read CSV File without using with statement
file = open('data.csv','r')
content = file.readlines()
print(content)
file.close()

# Read CSV File using with statement
with open('data.csv','r') as file:
  content = file.readlines()
  print(content)

# Using CSV Module
import csv
with open('data.csv','r') as file:
  content = csv.reader(file)
  for row in content:
    print(row)


# Write a file
data = [
  ['First name','Last name','Gender'],
  ['Arjun','Sudheer','Male'],
  ['John','Doe','Male']
]
with open('new_data.csv','w') as file:
  content = csv.writer(file)
  content.writerows(data)

print('CSV file was saved')


# Append a new line
new_entry = ['Joseph','Test','Male']
with open('new_data.csv','a') as file:
  content = csv.writer(file)
  content.writerow(new_entry)

print('New entry added')