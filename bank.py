import mysql.connector as sql
import random

class Database:
    def __init__ (self):
        self.conn = sql.connect(
            host="127.0.0.1",
            port=3306,
            user="root",
            password=""
        )
        self.conn.autocommit = True
        self.cursor = self.conn.cursor()
        self.setup_databaase()

    def setup_databaase(self):
        self.cursor.execute("CREATE DATABASE IF NOT EXISTS banking_db")
        self.cursor.execute("USE banking_db")

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                account_number VARCHAR(10) UNIQUE,
                full_name VARCHAR(100),
                email VARCHAR(100) UNIQUE,
                password VARCHAR(100),
                balance DECIMAL(15,2) DEFAULT 0.00,
                date_created DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions(
                id INT AUTO_INCREMENT PRIMARY KEY,
                account_number VARCHAR(10),
                transaction_type VARCHAR(20),
                amount DECIMAL(15,2),
                description TEXT,
                transaction_date DATETIME DEFAULT CURRENT_TIMESTAMP,
                balance_after DECIMAL(15,2) DEFAULT 0.00
            )
        """)

class Auth(Database):
    def register(self):
        name = input('Full name: ').strip().capitalize()
        email = input('Email address: ').strip()
        password = input('Password: ').strip()

        if not name or not email or not password:
            print('All fields are required')
            return

        account_number = str(random.randint(1000000000,9999999999))

        query = "INSERT INTO users(full_name,email,password,account_number)VALUES(%s,%s,%s,%s)"
        values = (name,email,password,account_number)
        self.cursor.execute(query,values)
        print('Account created successfully')
        print(f'Your account number: {account_number}')

    def login(self):
        acc = input('Account number: ').strip()
        pwd = input('Password: ').strip()

        query = "SELECT * FROM users WHERE account_number = %s AND password = %s"
        values = (acc,pwd)
        self.cursor.execute(query,values)
        user = self.cursor.fetchone()
        if user:
            print('Login successful')
            return acc
        else:
            print('Invalid credentials')
            return None
        
class Banking(Database):
    def deposit(self,acc):
        amount = float(input('Amount to deposit: '))

        query = "UPDATE users SET balance = balance + %s WHERE account_number = %s"
        values = (amount,acc)
        self.cursor.execute(query,values)

        self.cursor.execute("SELECT balance FROM users WHERE account_number = %s",(acc,))
        new_balance = self.cursor.fetchone()[0]

        self.cursor.execute("""
            INSERT INTO transactions(account_number,transaction_type,amount,description,balance_after)
            VALUES(%s,'Deposit',%s,'Cash deposit',%s)
        """, (acc,amount,new_balance))
        print('Deposit successful')
    
    def withdraw(self,acc):
        amount = float(input('Amount to withdraw: '))

        query = "SELECT balance FROM users WHERE account_number = %s"
        values = (acc,)
        self.cursor.execute(query,values)
        new_balance = self.cursor.fetchone()[0]

        if amount>new_balance:
            print('Insufficient funds')
            return
        
        query = "UPDATE users SET balance = balance - %s WHERE account_number = %s"
        values = (amount,acc)
        self.cursor.execute(query,values)

        closing_balance = new_balance - amount

        self.cursor.execute("""
            INSERT INTO transactions(account_number,transaction_type,amount,description,balance_after)
            VALUES(%s,'Withdrawal',%s,'Cash withdrawal',%s)
        """, (acc,amount,closing_balance))
        print('Withdrawal successful')

    def transfer(self,acc):
        amount = float(input('Amount to transfer: '))
        receiver = input('Receiver account number: ')

        query = "SELECT balance FROM users WHERE account_number = %s"
        values = (acc,)
        self.cursor.execute(query,values)
        sender_balance = self.cursor.fetchone()[0]

        query = "SELECT balance FROM users WHERE account_number = %s"
        values = (receiver,)
        self.cursor.execute(query,values)
        receiver_balance = self.cursor.fetchone()[0]

        if amount>sender_balance:
            print('Insufficient funds')
            return
        
        query = "UPDATE users SET balance = balance - %s WHERE account_number = %s"
        values = (amount,acc)
        self.cursor.execute(query,values)

        sender_closing = sender_balance - amount

        self.cursor.execute("""UPDATE users SET balance = balance + %s WHERE account_number = %s
        """, (amount,receiver))

        receiver_closing = receiver_balance + amount

        self.cursor.execute("""
            INSERT INTO transactions(account_number,transaction_type,amount,description,balance_after)
            VALUES
            (%s,'Transfer out',%s,'Cash transfer out',sender_closing),
            (%s,'Transfer in',%s,'Cash transfer in',receiver_closing)
        """, (acc,amount,receiver,amount))
        print('Transfer successful')

    def transaction_history(self,acc):
        query = "SELECT transaction_date,transaction_type,amount,balance_after FROM transactions WHERE account_number = %s ORDER BY transaction_date ASC"
        values = (acc,)
        self.cursor.execute(query,values)
        
        rows = self.cursor.fetchall()
        if not rows:
            print('No transaction found.')
            return
        
        print(f"{'DATE':<20}{'TYPE':<15}{'DEBIT':>12}{'CREDIT':>12}{'OPENING':>12}{'CLOSING':>12}")
        
        previous_balance = 0

        for date,t_type,amount,closing_balance in rows:
            opening_balance = previous_balance

            if t_type.lower() in ['withdrawal','transfer out']:
                debit = amount
                credit = ''
            else:
                debit = ''
                credit = amount
            
            closing_balance = closing_balance or 0

            print(
                f"{date.strftime('%d-%b-%Y %H:%M'):<20} "
                f"{t_type:<15} "
                f"{str(debit):>12} "
                f"{str(credit):>12} "
                f"{opening_balance:>12,.2f} "
                f"{closing_balance:>12,.2f}"
            )
        
            previous_balance = closing_balance
            
        
    def check_balance(self,acc):
        query = "SELECT balance FROM users WHERE account_number = %s"
        values = (acc,)
        self.cursor.execute(query,values)
        balance = self.cursor.fetchone()

        if balance:
            print(f'Your balance is: #{balance[0]}')
        else:
            print('Wrong account number')

class App(Auth,Banking):
    def run(self):
        while True:
            print("""
            1. Register
            2. Login
            #. Exit
            """)
            choice = input('Choice: ')
            if choice =='1':
                self.register()
            elif choice =='2':
                acc = self.login()
                if acc:
                    self.dashboard(acc)
            elif choice =='#':
                print('Goodbye!')
                break
            else:
                print('Invalid option!')

    def dashboard(self,acc):
        while True:
            print("""
            1. Deposit
            2. Withdraw
            3. Transfer
            4. Transaction history
            5. Check balance
            *. Back to dashboard
            #. Logout
            """)
            ch = input('Choice: ')
            if ch =='1':
                self.deposit(acc)
            elif ch =='2':
                self.withdraw(acc)
            elif ch =='3':
                self.transfer(acc)
            elif ch =='4':
                self.transaction_history(acc)
            elif ch =='5':
                self.check_balance(acc)
            elif ch =='*':
                break
            elif ch =='#':
                print('Goodbye!')
                exit()
            else:
                print('Invalid option!')


# print('Database created successfully')

app = App()
app.run()