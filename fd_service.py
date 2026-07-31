# fd_service.py
from login import authenticate_user

class FixedDepositService:
    @staticmethod
    def open_fd(username, password, amount, tenure_years, interest_rate=6.5):
        print("\n--- OPENING FIXED DEPOSIT ---")
        # Reusing login module
        account = authenticate_user(username, password)
        
        if not account:
            print("FD creation aborted due to failed login.\n")
            return False

        if account.withdraw(amount):
            maturity_amount = amount * (1 + (interest_rate / 100) * tenure_years)
            print(f"FD Created successfully for {username}!")
            print(f"Principal: ${amount} | Tenure: {tenure_years} yrs | Maturity: ${maturity_amount:.2f}")
            print(f"Remaining Account Balance: ${account.get_balance()}\n")
            return True
        else:
            print("FD creation failed: Insufficient balance.\n")
            return False