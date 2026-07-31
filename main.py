# main.py
from transaction import TransactionService
from fd_service import FixedDepositService
from rd_service import RecurringDepositService

# 1. Successful Money Transfer
TransactionService.transfer(
    sender_username="alice",
    sender_password="secret123",
    receiver_username="bob",
    amount=500
)

# 2. Open FD with WRONG password (Demonstrating security guardrail)
FixedDepositService.open_fd(
    username="alice",
    password="wrong_password",
    amount=1000,
    tenure_years=2
)

# 3. Open FD with CORRECT password
FixedDepositService.open_fd(
    username="alice",
    password="secret123",
    amount=1000,
    tenure_years=2
)

# 4. Open RD with CORRECT password
RecurringDepositService.open_rd(
    username="bob",
    password="pass456",
    monthly_amount=200,
    tenure_months=12
)