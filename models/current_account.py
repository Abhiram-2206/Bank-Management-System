from datetime import datetime
from .account import Account
class CurrentAccount(Account):
    def __init__(self, acc_no: str, customer_name: str,
                 initial_balance: float = 0.0,
                 overdraft_limit: float = 100000.0):
        super().__init__(acc_no, customer_name, initial_balance)
        self._overdraft_limit = overdraft_limit
    def calculate_interest(self) -> float:
        return 0.0
    def get_acc_type(self) -> str:
        return "CURRENT ACCOUNT"
    def get_overdraft_limit(self) -> float:
        return self._overdraft_limit
    def withdraw(self, amount: float) -> bool:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if self._balance - amount >= -self._overdraft_limit:
            self._balance -= amount
            transaction = {
                'type': 'WITHDRAWAL',
                'amount': amount,
                'timestamp': datetime.now().strftime('%d-%m-%Y %H-%M-%S'),
                'balance': self._balance
            }
            self._transaction_history.append(transaction)
            return True
        return False