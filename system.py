from services.bank import Bank
from services.atm import ATM
class BankManagementSystem:
    def __init__(self):
        self._bank = Bank("Indian National Bank")
        self._atm = ATM(self._bank)
    def display_menu(self):
        print("\n" + "="*50)
        print(" HERE ARE OUR INB PORTAL SERVICES ")
        print("="*50)
        print("1.Create Customer")
        print("2.Create Account")
        print("3.List Customers")
        print("4.List Accounts")
        print("5.ATM Services")
        print("6.Exit")
        print("="*50)
    def run(self):
        print("\n==================================== WELCOME TO THE INDIAN NATIONAL BANK 🛕 ========================================")
        while True:
            self.display_menu()
            choice = input("Enter your choice (1-6): ").strip()

            if choice == "1":
                self._create_customer_name()
            elif choice == "2":
                self._create_account_menu()
            elif choice == "3":
                self._bank.list_customers()
            elif choice == "4":
                self._bank.list_accounts()
            elif choice == "5":
                self._atm_menu()
            elif choice == "6":
                print("Thank You for using Indian National Bank System!")
                break
            else:
                print("Invalid Choice! Please Try Again")
    def _create_customer_name(self):
        print("\n ----- Create New Customer ----- ")
        name = input("Enter Customer Name: ").strip()
        email = input("Enter Customer Email: ").strip()
        phone = input("Enter Customer Phone Number: ").strip()
        customer = self._bank.create_customer(name, email, phone)
        if customer:
            print(f"Customer created with ID: {customer.get_customer_id()}")

    def _create_account_menu(self):
        print("\n--- Create New Account ---")
        customer_id = input("Enter Customer ID: ").strip()
        account_type = input("Enter account type (savings/current): ").strip()
        initial_balance = float(input("Enter initial balance in INR: ").strip() or "0")
        account = self._bank.create_account(customer_id, account_type, initial_balance)
        if account:
            print(f"Account created successfully! Number: {account.get_acc_no()}")   
    def _atm_menu(self):
        print("\n ----- ATM SERVICES -----")
        acc_no = input("Enter Account Number: ").strip()
        account = self._atm.authenticate(acc_no,"6225")

        if account:
            while True:
                print("\nATM Menu:")
                print("1. Check Balance")
                print("2. Withdraw")
                print("3. Deposit")
                print("4. Exit")
                atm_choice = input("Enter choice (1-4): ").strip()
                if atm_choice == "1":
                    self._atm.check_balance(account)
                elif atm_choice == "2":
                    try:
                        amount = float(input("Enter amount to withdraw in INR: ").strip())
                        self._atm.withdraw(account, amount)
                    except ValueError:
                        print("Invalid amount!")
                elif atm_choice == "3":
                    try:
                        amount = float(input("Enter amount to deposit in INR: ").strip())
                        self._atm.deposit(account, amount)
                    except ValueError:
                        print("Invalid amount!")
                elif atm_choice == "4":
                    break
                else:
                    print("Invalid choice!")
        else:
            print("Authentication failed! Account not found or inactive.")
