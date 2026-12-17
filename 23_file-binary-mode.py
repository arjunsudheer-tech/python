# File Binary Mode (Audio , Images and Video)
file = open('ronaldo.jpg','rb')
data = file.read()
print(data)
file.close()

# r+ => read and write mode
file = open('example.txt','r+')
content = file.read()
print(content)
file.write('\nAdding a new line')
file.close()

# w+ => write and read mode
file = open('example.txt','w+')
file.write('This will override the existing content')
file.seek(0)
content = file.read()
print(content)
file.close()

# a+ => append and read mode
file = open('example.txt','a+')
file.write('\nAppending new content')
file.seek(0)
content = file.read()
print(content)
file.close()