# database = []
# for x in range(100):
#     print('''
#     Welcome to my Todo application
#     1. Add a todo
#     2. Delete a todo
#     3. View
#     4. Clear all
#     #. Exit
#     ''')
#     choice = input('Choice: ').strip()
#     if choice == '1':
#         todo = input("Todo:").strip().capitalize()
#         if todo == '':
#             print('Todo cannot be empty')
#         else:
#             database.append(todo)
#             print('Todo added')
#     elif choice == '3':
#         if database == []:
#             print('No todo yet')
#         else:
#             num = 1
#             for x in database:
#                 print(f'{num}.{x}')
#                 num += 1
#     elif choice == '#':
#         print('Bye Bye')
#         exit()
#     elif choice == '4':
#         database.clear
#         print('All todos cleared')
#     else:
#         print('Invalid option')


database = []
def add_todo():
    todo = input("Todo:").strip().capitalize()
    if todo == '':
            print('Todo cannot be empty')
    else:
            todo_obj = {
                'todo': todo,
                'completed': False
            }
            database.append(todo_obj)
            print('Todo added')
def delete_todo():
    no = int(input('Remove todo number?'))
    if no > len(database) or no < 1:
            print('Invalid todo number')
    else:
            database.pop(no - 1)
            print('Todo removed')
def view_todo():
    if database == []:
            print('No todo yet')
    else:
            num = 1
            for x in database:
                todo = x['todo']
                status = x['completed']
                print(f'{num}.{todo} - {'[Completed]' if status else '[Not Completed]'}')
                num += 1
def mark_completed():
    no = int(input('Complete todo number?'))
    if no > len(database) or no < 1:
            print('Invalid todo number')
    else:
            database[no - 1]['completed'] = True
            print('Todo completed')
def clear_all():
    database.clear()
    print('All todos cleared')

while True:
    print('''
    Welcome to my Todo application
    1. Add a todo
    2. Delete a todo
    3. View
    4. Mark as completed
    5. Clear all
    #. Exit
    ''')
    choice = input('Choice: ').strip()
    if choice == '1':
        add_todo()
    elif choice == '2':
        delete_todo()
    elif choice == '3':
        view_todo()
    elif choice =='4':
        mark_completed()
    elif choice == '5':
        clear_all()
    elif choice == '#':
        print('Bye Bye')
        exit()
    
    else:
        print('Invalid option')