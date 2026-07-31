# login.py
from user_db import ACCOUNTS

def authenticate_user(username, password_input):
    """
    Reusable function to authenticate credentials.
    Returns the account object if successful, None if failed.
    """
    account = ACCOUNTS.get(username.lower())
    
    if account and account.verify_password(password_input):
        print(f"Authentication Successful for user '{username}'.")
        return account
    else:
        print(f"Authentication Failed for user '{username}'. Invalid credentials.")
        return None