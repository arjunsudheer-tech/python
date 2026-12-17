import csv 
with open('data.csv','r') as file:
  content = csv.DictReader(file)
  for row in content:
    print(row)


data = [
  {'Name': 'David' , 'Email': 'david@example.com', 'Phone Number': '9234567890'},
  {'Name': 'Emma' , 'Email': 'emma@example.com', 'Phone Number': '9567890123'},
]
with open('dict_data.csv','w') as file:
  fieldnames = ['Name','Email','Phone Number']
  content = csv.DictWriter(file , fieldnames=fieldnames)
  content.writeheader()
  content.writerows(data)

print('CSV file created successfully')

