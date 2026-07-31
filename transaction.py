# transaction.py
from login import authenticate_user
from user_db import ACCOUNTS

class TransactionService:
    @staticmethod
    def transfer(sender_username, sender_password, receiver_username, amount):
        print("\n--- INITIATING MONEY TRANSFER ---")
        # Step 1: Reusing login module
        sender_account = authenticate_user(sender_username, sender_password)
        
        if not sender_account:
            print("Transaction aborted due to failed login.\n")
            return False

        receiver_account = ACCOUNTS.get(receiver_username.lower())
        if not receiver_account:
            print(f"Receiver '{receiver_username}' not found.\n")
            return False

        # Step 2: Execute operation if authenticated
        if sender_account.withdraw(amount):
            receiver_account.deposit(amount)
            print(f"Success: Transferred ${amount} to {receiver_username}.")
            print(f"Updated Balance: ${sender_account.get_balance()}\n")
            return True
        else:
            print("Transfer failed: Insufficient funds.\n")
            return False