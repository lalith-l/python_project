from datetime import datetime
import json
import os

class Account:
    def __init__(self, account_number, name, initial_balance=0):
        self.__account_number = account_number  # Private attribute
        self.__name = name
        self.__balance = float(initial_balance)
        self.__transaction_history = []
        self.__created_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._add_transaction("Account Created", initial_balance, "CREDIT")
    
    # Getter methods (encapsulation)
    def get_account_number(self):
        return self.__account_number
    
    def get_name(self):
        return self.__name
    
    def get_balance(self):
        return self.__balance
    
    def get_transaction_history(self):
        return self.__transaction_history.copy()
    
    def _add_transaction(self, description, amount, type_):
        """Private method to add transaction to history"""
        transaction = {
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'description': description,
            'amount': amount,
            'type': type_,
            'balance_after': self.__balance
        }
        self.__transaction_history.append(transaction)
    
    def deposit(self, amount):
        if amount <= 0:
            return False, "Amount must be positive"
        
        self.__balance += amount
        self._add_transaction(f"Deposit", amount, "CREDIT")
        return True, f"Successfully deposited ${amount:.2f}"
    
    def withdraw(self, amount):
        if amount <= 0:
            return False, "Amount must be positive"
        
        if amount > self.__balance:
            return False, "Insufficient funds"
        
        self.__balance -= amount
        self._add_transaction(f"Withdrawal", amount, "DEBIT")
        return True, f"Successfully withdrew ${amount:.2f}"
    
    def transfer(self, amount, target_account):
        if amount <= 0:
            return False, "Amount must be positive"
        
        if amount > self.__balance:
            return False, "Insufficient funds"
        
        # Withdraw from this account
        self.__balance -= amount
        self._add_transaction(f"Transfer to {target_account.get_account_number()}", amount, "DEBIT")
        
        # Deposit to target account
        target_account.__balance += amount
        target_account._add_transaction(f"Transfer from {self.__account_number}", amount, "CREDIT")
        
        return True, f"Successfully transferred ${amount:.2f} to account {target_account.get_account_number()}"
    
    def display_info(self):
        print(f"\n=== Account Information ===")
        print(f"Account Number: {self.__account_number}")
        print(f"Account Holder: {self.__name}")
        print(f"Current Balance: ${self.__balance:.2f}")
        print(f"Account Created: {self.__created_date}")
    
    def display_transaction_history(self, limit=10):
        print(f"\n=== Transaction History (Last {limit}) ===")
        recent_transactions = self.__transaction_history[-limit:]
        
        for transaction in recent_transactions:
            symbol = "+" if transaction['type'] == "CREDIT" else "-"
            print(f"{transaction['date']} | {symbol}${transaction['amount']:.2f} | {transaction['description']}")
            print(f"    Balance: ${transaction['balance_after']:.2f}")
        
        if len(self.__transaction_history) > limit:
            print(f"... and {len(self.__transaction_history) - limit} more transactions")

class Bank:
    def __init__(self, name):
        self.name = name
        self.accounts = {}
        self.next_account_number = 1001
        self.data_file = "bank_data.json"
        self.load_data()
    
    def create_account(self, name, initial_deposit=0):
        if initial_deposit < 0:
            return None, "Initial deposit cannot be negative"
        
        account_number = str(self.next_account_number)
        account = Account(account_number, name, initial_deposit)
        self.accounts[account_number] = account
        self.next_account_number += 1
        self.save_data()
        
        return account, f"Account created successfully! Account Number: {account_number}"
    
    def get_account(self, account_number):
        return self.accounts.get(account_number)
    
    def list_accounts(self):
        if not self.accounts:
            print("No accounts found!")
            return
        
        print(f"\n=== {self.name} - All Accounts ===")
        for acc_num, account in self.accounts.items():
            print(f"#{acc_num} - {account.get_name()} - Balance: ${account.get_balance():.2f}")
    
    def save_data(self):
        """Save account data to JSON file"""
        data = {
            'next_account_number': self.next_account_number,
            'accounts': {}
        }
        
        for acc_num, account in self.accounts.items():
            data['accounts'][acc_num] = {
                'name': account.get_name(),
                'balance': account.get_balance(),
                'history': account.get_transaction_history()
            }
        
        try:
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def load_data(self):
        """Load account data from JSON file"""
        if not os.path.exists(self.data_file):
            return
        
        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
            
            self.next_account_number = data.get('next_account_number', 1001)
            
            for acc_num, acc_data in data.get('accounts', {}).items():
                account = Account(acc_num, acc_data['name'], 0)
                account._Account__balance = acc_data['balance']
                account._Account__transaction_history = acc_data.get('history', [])
                self.accounts[acc_num] = account
        
        except Exception as e:
            print(f"Error loading data: {e}")

def banking_system():
    bank = Bank("PyBank")
    
    print(f"Welcome to {bank.name}!")
    
    while True:
        print(f"\n=== {bank.name} Main Menu ===")
        print("1. Create Account")
        print("2. Login to Account")
        print("3. List All Accounts")
        print("4. Exit")
        
        choice = input("\nChoose option (1-4): ").strip()
        
        if choice == '1':
            name = input("Enter account holder name: ").strip()
            if not name:
                print("Name cannot be empty!")
                continue
            
            try:
                initial_deposit = float(input("Enter initial deposit (0 or more): ") or "0")
                account, message = bank.create_account(name, initial_deposit)
                print(message)
                if account:
                    account.display_info()
            except ValueError:
                print("Invalid amount!")
        
        elif choice == '2':
            acc_num = input("Enter account number: ").strip()
            account = bank.get_account(acc_num)
            
            if not account:
                print("Account not found!")
                continue
            
            account_menu(account, bank)
        
        elif choice == '3':
            bank.list_accounts()
        
        elif choice == '4':
            bank.save_data()
            print("Thank you for using PyBank!")
            break
        
        else:
            print("Invalid option!")

def account_menu(account, bank):
    while True:
        print(f"\n=== Account Menu - {account.get_name()} ===")
        print("1. View Account Info")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Transfer Money")
        print("5. Transaction History")
        print("6. Back to Main Menu")
        
        choice = input("\nChoose option (1-6): ").strip()
        
        if choice == '1':
            account.display_info()
        
        elif choice == '2':
            try:
                amount = float(input("Enter deposit amount: $"))
                success, message = account.deposit(amount)
                print(message)
            except ValueError:
                print("Invalid amount!")
        
        elif choice == '3':
            try:
                amount = float(input("Enter withdrawal amount: $"))
                success, message = account.withdraw(amount)
                print(message)
            except ValueError:
                print("Invalid amount!")
        
        elif choice == '4':
            target_acc_num = input("Enter target account number: ").strip()
            target_account = bank.get_account(target_acc_num)
            
            if not target_account:
                print("Target account not found!")
                continue
            
            if target_account == account:
                print("Cannot transfer to the same account!")
                continue
            
            try:
                amount = float(input("Enter transfer amount: $"))
                success, message = account.transfer(amount, target_account)
                print(message)
                bank.save_data()  # Save after transfer
            except ValueError:
                print("Invalid amount!")
        
        elif choice == '5':
            try:
                limit = int(input("Number of recent transactions to show (default 10): ") or "10")
                account.display_transaction_history(limit)
            except ValueError:
                account.display_transaction_history()
        
        elif choice == '6':
            break
        
        else:
            print("Invalid option!")
           # Add this at the very end of your file
if __name__ == "__main__":
    banking_system()