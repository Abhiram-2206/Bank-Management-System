from typing import List
from .account import Account
class Customer:
    def __init__(self, customer_id: str, name: str, email: str, phone: str):
        self._customer_id = customer_id
        self._name = name
        self._email = email
        self._phone = phone
        self._accounts = []
    def add_account(self, account: Account):
        if account not in self._accounts:
            self._accounts.append(account)
    def remove_account(self, acc_no: str) -> bool:
        for i, account in enumerate(self._accounts):
            if account.get_acc_no() == acc_no:
                del self._accounts[i]
                return True
        return False
    def get_acc(self) -> List[Account]:
        return self._accounts.copy()
    def get_customer_id(self) -> str:
        return self._customer_id
    def get_name(self) -> str:
        return self._name
    def get_email(self) -> str:
        return self._email
    def get_phone(self) -> str:
        return self._phone
    def get_total_balance(self):
        return sum(acc.get_balance() for acc in self._accounts)