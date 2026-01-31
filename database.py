import mysql.connector as sql
class Todo_app:
    def __init__ (self):
        self.conn = sql.connect(
            host="127.0.0.1",
            port=3306,
            user="root",
            password="",
            database = 'todo_db'
        )
        self.conn.autocommit = True
        self.mycursor = self.conn.cursor()
        self.setup_db()

    def setup_db(self):
        self.mycursor.execute("CREATE DATABASE IF NOT EXISTS todo_db")
        self.mycursor.execute('''
            CREATE TABLE IF NOT EXISTS todos(
                id INT AUTO_INCREMENT PRIMARY KEY,
                todo VARCHAR(100),
                description TEXT,
                status BOOLEAN DEFAULT FALSE,
                date_created DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')

#     def home(self):
#         print("""
#             1. Add Todo
#             2. Edit Todo  
#             3. Delete Todo
#             4. Mark as completed
#             5. View Todo
#             #. Exit           
#         """)

#         choice = input("Choice: ")
#         if choice == '1':
#             self.add_todo()
#         elif choice == '2':
#             self.edit_todo()
#         elif choice == '3':
#             self.delete_todo()
#         elif choice == '4':
#             self.todo_completed()
#         elif choice == '5':
#             self.view_todo()
#         elif choice == '#':
#             exit()

#     def add_todo(self):
#         todo = input("Todo:").strip().capitalize()
#         description = input("Description: ").strip().capitalize()
#         if not todo or not description:
#             print("Fill in all fields")
#             self.home()

#         query = "INSERT INTO todos(todo,description) VALUES (%s,%s)"
#         values = (todo, description)
#         self.mycursor.execute(query,values)
#         print("Todo added")
#         self.home()

#     def view_todo(self):
#         self.mycursor.execute("SELECT * FROM todos")
#         details = self.mycursor.fetchall()
#         if not details:
#             print("No Todos found")
#         else:
#             for t in details:
#                 print(t)
#         self.home()

#     def edit_todo(self):
#         todo_id = input('Input the Todo ID: ').strip()
#         new_todo = input('Input the new Todo: ').strip().capitalize()
#         new_desc = input('Input the new description: ')

#         if not todo_id:
#             print("No Todos found")
#             self.home()
#             return
        
#         query = "UPDATE todos SET todo = %s,description = %s WHERE id = %s"
#         values = (new_todo,new_desc,todo_id)
#         self.mycursor.execute(query,values)
#         print("Todo updated successfully")
#         self.home()

#     def delete_todo(self):
#         todo_id = input('Input the Todo ID: ').strip()
#         if not todo_id:
#             print("No Todos found")
#             self.home()
#             return
        
#         query = "DELETE FROM todos WHERE id= %s"
#         values = (int(todo_id),)
#         self.mycursor.execute(query,values)
#         print("Todo deleted successfully")
#         self.home()

#     def todo_completed(self):
#         todo_id = input('Input the Todo ID: ').strip()
#         if not todo_id:
#             print("No Todos found")
#             self.home()
#             return
        
#         query = "UPDATE todos SET status = TRUE WHERE id = %s"
#         values = (int(todo_id),)
#         self.mycursor.execute(query,values)
#         print("Todo marked as completed")
#         self.home()

# app = Todo_app()
# app.home()
