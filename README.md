BANK MANAGEMENT SYSTEM

Project Overview

A modular and object-oriented Bank Management System built using Python.
This project demonstrates clean architecture, separation of concerns,
and real-world OOP principles similar to backend banking systems.

Features

Customer Management: - Generate unique customer IDs - Store customer
details (Name, Email, Phone) - Support multiple accounts per customer -
Calculate total balance across all accounts

Account Management: - Auto-generate account numbers - Savings Account
with interest calculation - Current Account with overdraft facility -
Deposit and withdrawal operations - Transaction tracking

ATM Services: - Account authentication - Balance inquiry - Deposit
funds - Withdraw funds - Session-based ATM interaction

OOP Concepts Implemented

-   Abstraction (Abstract base class: Account)
-   Inheritance (SavingsAccount, CurrentAccount)
-   Polymorphism (Method overriding)
-   Encapsulation (Protected attributes)
-   Modular Architecture (models, services, system layers)

Project Structure

BANK_MANAGEMENT_SYSTEM/ 
	│ 
	├── models/ 
	│ ├── __init__.py 
	│ ├── account.py 
	│ ├── savings_account.py 
	│ ├── current_account.py 
	│ └── customer.py 
	│ ├── services/ 
	│ ├── __init__.py 
	│ ├── bank.py 
	│ └── atm.py 
	│ 
	├── system.py 
	├── main.py 
	└── README.txt

How to Run

1.  Navigate to the project folder: cd BANK_MANAGEMENT_SYSTEM

2.  Run the application: python main.py

Main Menu Options

1.  Create Customer
2.  Create Account
3.  List Customers
4.  List Accounts
5.  ATM Services
6.  Exit

Future Enhancements

-   Add secure PIN authentication
-   Add transaction history viewer
-   Implement JSON data persistence
-   Integrate SQLite database
-   Convert to Flask Web Application
-   Add logging system
-   Develop REST API version

Author

Abhiram Chander Sai

License

This project is developed for educational and learning purposes.
