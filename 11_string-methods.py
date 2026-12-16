words = ' Hello this is Python and is Python'

print(words.lower())
print(words.upper())
print(words.strip())
print(words.replace('Python','JavaScript'))

new_words = words.split()
print(new_words)
print((' ').join(new_words))

print(words.find('Python'))
print(words.count('Python'))
print(words.startswith(' '))
print(words.endswith('Python'))