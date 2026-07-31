# rd_service.py
from login import authenticate_user

class RecurringDepositService:
    @staticmethod
    def open_rd(username, password, monthly_amount, tenure_months):
        print("\n--- OPENING RECURRING DEPOSIT ---")
        # Reusing login module
        account = authenticate_user(username, password)
        
        if not account:
            print("RD setup aborted due to failed login.\n")
            return False

        if account.withdraw(monthly_amount):
            print(f"RD Setup successfully for {username}!")
            print(f"First monthly installment of ${monthly_amount} deducted.")
            print(f"Remaining Account Balance: ${account.get_balance()}\n")
            return True
        else:
            print("RD setup failed: Insufficient balance for initial installment.\n")
            return False