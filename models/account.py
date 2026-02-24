from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Dict
class Account(ABC):
    def __init__(self, acc_no: str, customer_name: str, initial_balance: float = 0.0):
        self._acc_no = acc_no
        self._customer_name = customer_name
        self._balance = initial_balance
        self._transaction_history = []
        self._is_active = True
    @abstractmethod
    def calculate_interest(self) -> float:
        pass
    @abstractmethod
    def get_acc_type(self) -> str:
        pass
    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        if not self._is_active:
            raise Exception("Account is not active")
        self._balance += amount
        transaction = {
            'type': 'DEPOSIT',
            'amount': amount,
            'timestamp': datetime.now().strftime('%d-%m-%Y %H-%M-%S'),
            'balance': self._balance
        }
        self._transaction_history.append(transaction)
        return True
    def withdraw(self, amount: float) -> bool:
        if amount <= 0 or amount > self._balance:
            return False
        self._balance -= amount
        transaction = {
            'type': 'WITHDRAWAL',
            'amount': amount,
            'timestamp': datetime.now().strftime('%d-%m-%Y %H-%M-%S'),
            'balance': self._balance
        }
        self._transaction_history.append(transaction)
        return True
    def get_balance(self) -> float:
        return self._balance
    def get_acc_no(self) -> str:
        return self._acc_no
    def get_customer_name(self) -> str:
        return self._customer_name
    def get_transaction_history(self) -> List[Dict]:
        return self._transaction_history.copy()
    def is_active(self) -> bool:
        return self._is_active
    def deactivate(self):
        self._is_active = False