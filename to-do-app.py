tasks = []

def add_task():
  task = input('Enter the task : ')
  tasks.append(task)
  print(f"Task {task} has been added successfully.")

def remove_task():
  show_tasks()
  try:
    task_number = int(input('Enter the task number to remove : '))
    remove_task = tasks.pop(task_number - 1)
    print(f'Task {remove_task} removed successfully')
  except (IndexError , ValueError):
    print('Invalid task number')

def show_tasks():
  if not tasks:
    print('No tasks in the list');
  else:
    print('\nHere is your To-do list')
    for i,task in enumerate(tasks , start=1):
      print(i , task)

def main():
  while True:
    print('\nOptions: 1.Add task 2.Remove task 3.Show Tasks 4.Exit')
    choice = input('Enter the choice : ')

    if choice == '1':
      add_task()
    elif choice == '2':
      remove_task()
    elif choice == '3':
      show_tasks()
    elif choice == '4':
      print('Exiting to-do list. Bye!!!')
      break
    else:
      print('Invalid choice. Try again!')


main()