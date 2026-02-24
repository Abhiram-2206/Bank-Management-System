import random
from datetime import datetime
from typing import Optional
from models.customer import Customer
from models.savings_account import SavingsAccount
from models.current_account import CurrentAccount
from models.account import Account
class Bank:
    def __init__(self, bank_name: str):
        self._bank_name = bank_name
        self._customers = {}
        self._accounts = {}
        self._used_customer_ids = set()
        self._used_acc_numbers = set()
    def _generate_customer_id(self) -> str:
        while True:
            random_id = f"{random.randint(10000, 99999)}"
            if random_id not in self._used_customer_ids:
                self._used_customer_ids.add(random_id)
                return random_id
    def _generate_account_number(self) -> str:
        bank_code = "INB"
        year = datetime.now().year

        while True:
            random_part = random.randint(100000, 999999)
            acc_no = f"{bank_code}{year}{random_part}"

            if acc_no not in self._used_acc_numbers:
                self._used_acc_numbers.add(acc_no)
                return acc_no
    def create_customer(self, name: str, email: str, phone: str) -> Customer:
        customer_id = self._generate_customer_id()
        customer = Customer(customer_id, name, email, phone)
        self._customers[customer_id] = customer
        return customer
    def create_account(self, customer_id: str,
                       account_type: str,
                       initial_balance: float = 0.0,
                       **kwargs) -> Optional[Account]:
        if customer_id not in self._customers:
            print("Customer not found")
            return None
        acc_no = self._generate_account_number()
        customer = self._customers[customer_id]
        if account_type.lower() == "savings":
            account = SavingsAccount(acc_no, customer.get_name(), initial_balance)
        elif account_type.lower() == "current":
            account = CurrentAccount(acc_no, customer.get_name(), initial_balance)
        else:
            print("Invalid account type!")
            return None
        customer.add_account(account)
        self._accounts[acc_no] = account
        return account
    def get_account(self, acc_no: str) -> Optional[Account]:
        return self._accounts.get(acc_no)
    def list_customers(self):
        print(f"\n===== {self._bank_name} - Customer List =====")

        if not self._customers:
            print("No customers found.")
            return

        for customer_id, customer in self._customers.items():
            accounts = customer.get_acc()
            total_balance = customer.get_total_balance()

            print(f"\nCustomer ID: {customer_id}")
            print(f"Name: {customer.get_name()}")
            print(f"Email: {customer.get_email()}")
            print(f"Phone: {customer.get_phone()}")
            print(f"Number of Accounts: {len(accounts)}")
            print(f"Total Balance: Rs.{total_balance:,.2f}")
    def list_accounts(self):
        print(f"\n===== {self._bank_name} - Accounts List =====")

        if not self._accounts:
            print("No accounts found.")
            return

        for acc_no, account in self._accounts.items():
            status = "Active" if account.is_active() else "Inactive"

            print(f"\nAccount Number: {acc_no}")
            print(f"Type: {account.get_acc_type()}")
            print(f"Customer: {account.get_customer_name()}")
            print(f"Balance: Rs.{account.get_balance():,.2f}")
            print(f"Status: {status}")