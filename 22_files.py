# Read a file - default text mode t

file = open('example.txt','r')
content = file.read()
print(content)
file.close()

# Write a file
file = open('example.txt','w')
file.write('My name is Arjun S')
file.close()

# Append to a file
file = open('example.txt','a')
file.write('\nI am 25 years old.')
file.close()

# Exclusive creation mode = 'x'
try:
  file = open('example-x.txt','x')
  file.write('This will only write if the file does not exist')
  file.close()
except FileExistsError:
  print('File already exist')