from models.account import Account
from services.bank import Bank
class ATM:
    def __init__(self, bank: Bank):
        self._bank = bank
    def authenticate(self, acc_no: str, pin: str):
        account = self._bank.get_account(acc_no)
        if account and account.is_active():
            return account
        return None
    def check_balance(self, account: Account):
        print(f"\nAccount Balance: Rs.{account.get_balance():,.2f}")
        print(f"Account Type: {account.get_acc_type()}")
        print(f"Account Number: {account.get_acc_no()}")
    def withdraw(self, account: Account, amount: float):
        if account.withdraw(amount):
            print("Withdrawal successful")
        else:
            print("Withdrawal failed")
    def deposit(self, account: Account, amount: float):
        if account.deposit(amount):
            print("Deposit successful")
        else:
            print("Deposit failed")