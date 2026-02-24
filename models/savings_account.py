from .account import Account
class SavingsAccount(Account):
    def __init__(self, acc_no: str, customer_name: str,
                 initial_balance: float = 0.0,
                 interest_rate: float = 4.0):
        super().__init__(acc_no, customer_name, initial_balance)
        self._interest_rate = interest_rate
    def calculate_interest(self) -> float:
        return (self._balance * self._interest_rate) / 100
    def get_acc_type(self) -> str:
        return "SAVINGS ACCOUNT"
    def get_interest_rate(self):
        return self._interest_rate