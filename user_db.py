# user_db.py

class BankAccount:
    def __init__(self, username, password, initial_balance=0.0):
        self.username = username
        self.__password = password  # Encapsulated private password
        self.__balance = initial_balance

    def verify_password(self, password_input):
        return self.__password == password_input

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        return False

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return True
        return False

# In-memory storage for demonstration
ACCOUNTS = {
    "alice": BankAccount("alice", "secret123", 5000.0),
    "bob": BankAccount("bob", "pass456", 1000.0)
}