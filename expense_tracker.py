# Expense Tracker (with CSV) - Fixed Standalone Version
import csv
import os
from datetime import datetime, timedelta

class ExpenseTracker:
    def __init__(self):
        self.filename = "expenses.csv"
        self.categories = [
            "Food", "Transportation", "Entertainment", "Shopping", 
            "Bills", "Healthcare", "Education", "Other"
        ]
        self.ensure_csv_exists()
    
    def ensure_csv_exists(self):
        if not os.path.exists(self.filename):
            with open(self.filename, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(['Date', 'Category', 'Description', 'Amount'])
    
    def add_expense(self, category, description, amount):
        try:
            amount = float(amount)
            if amount <= 0:
                return False, "Amount must be positive"
            
            with open(self.filename, 'a', newline='') as file:
                writer = csv.writer(file)
                date = datetime.now().strftime("%Y-%m-%d")
                writer.writerow([date, category, description, amount])
            
            return True, f"Added expense: ${amount:.2f} for {description}"
        
        except ValueError:
            return False, "Invalid amount"
        except Exception as e:
            return False, f"Error saving expense: {e}"
    
    def get_expenses(self, days=None):
        expenses = []
        try:
            with open(self.filename, 'r') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    if days:
                        expense_date = datetime.strptime(row['Date'], "%Y-%m-%d")
                        cutoff_date = datetime.now() - timedelta(days=days)
                        if expense_date < cutoff_date:
                            continue
                    
                    row['Amount'] = float(row['Amount'])
                    expenses.append(row)
        
        except FileNotFoundError:
            pass
        except Exception as e:
            print(f"Error reading expenses: {e}")
        
        return expenses
    
    def display_expenses(self, expenses):
        if not expenses:
            print("No expenses found!")
            return
        
        total = sum(exp['Amount'] for exp in expenses)
        
        print(f"\n=== Expenses (Total: ${total:.2f}) ===")
        for exp in expenses:
            print(f"{exp['Date']} | {exp['Category']:12} | ${exp['Amount']:>8.2f} | {exp['Description']}")
    
    def get_category_summary(self, days=None):
        expenses = self.get_expenses(days)
        
        summary = {}
        for expense in expenses:
            category = expense['Category']
            amount = expense['Amount']
            summary[category] = summary.get(category, 0) + amount
        
        return summary
    
    def display_category_summary(self, days=None):
        summary = self.get_category_summary(days)
        
        if not summary:
            print("No expenses found!")
            return
        
        total = sum(summary.values())
        period = f"Last {days} days" if days else "All time"
        
        print(f"\n=== Expense Summary ({period}) ===")
        print(f"Total Spent: ${total:.2f}\n")
        
        # Sort by amount (highest first)
        sorted_categories = sorted(summary.items(), key=lambda x: x[1], reverse=True)
        
        for category, amount in sorted_categories:
            percentage = (amount / total) * 100
            print(f"{category:15} | ${amount:>8.2f} | {percentage:>5.1f}%")
    
    def delete_expenses_by_category(self, category):
        expenses = self.get_expenses()
        remaining = [exp for exp in expenses if exp['Category'] != category]
        
        deleted_count = len(expenses) - len(remaining)
        
        if deleted_count == 0:
            return False, f"No expenses found in category '{category}'"
        
        # Rewrite file with remaining expenses
        try:
            with open(self.filename, 'w', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=['Date', 'Category', 'Description', 'Amount'])
                writer.writeheader()
                writer.writerows(remaining)
            
            return True, f"Deleted {deleted_count} expense(s) from category '{category}'"
        
        except Exception as e:
            return False, f"Error deleting expenses: {e}"
    
    def get_monthly_breakdown(self):
        expenses = self.get_expenses()
        monthly_data = {}
        
        for expense in expenses:
            date_obj = datetime.strptime(expense['Date'], "%Y-%m-%d")
            month_key = date_obj.strftime("%Y-%m")
            
            if month_key not in monthly_data:
                monthly_data[month_key] = 0
            
            monthly_data[month_key] += expense['Amount']
        
        return monthly_data
    
    def display_monthly_breakdown(self):
        monthly_data = self.get_monthly_breakdown()
        
        if not monthly_data:
            print("No expense data found!")
            return
        
        print(f"\n=== Monthly Spending Breakdown ===")
        
        # Sort by month (newest first)
        sorted_months = sorted(monthly_data.items(), reverse=True)
        
        for month, amount in sorted_months:
            # Convert month back to readable format
            date_obj = datetime.strptime(month, "%Y-%m")
            month_name = date_obj.strftime("%B %Y")
            print(f"{month_name:15} | ${amount:>10.2f}")
        
        total = sum(monthly_data.values())
        avg_monthly = total / len(monthly_data)
        print(f"\nAverage Monthly: ${avg_monthly:.2f}")

def expense_tracker_app():
    print("💰 Welcome to Personal Expense Tracker!")
    print("📊 Track your spending and analyze patterns")
    
    tracker = ExpenseTracker()
    
    while True:
        print(f"\n=== Expense Tracker Menu ===")
        print("1. 💵 Add Expense")
        print("2. 📋 View All Expenses") 
        print("3. 🔍 View Recent Expenses")
        print("4. 📊 Category Summary")
        print("5. 📅 Monthly Summary")
        print("6. 🗓️  Monthly Breakdown")
        print("7. 🗑️  Delete by Category")
        print("8. 💡 Spending Tips")
        print("9. 🚪 Exit")
        
        choice = input("\nChoose option (1-9): ").strip()
        
        if choice == '1':
            print(f"\n💳 Adding New Expense")
            print("Available categories:", ", ".join(tracker.categories))
            
            category = input("Enter category: ").strip().title()
            
            if category not in tracker.categories:
                print(f"⚠️  '{category}' is not in predefined categories.")
                add_new = input("Add this as a new category? (y/n): ").lower()
                if add_new.startswith('y'):
                    tracker.categories.append(category)
                    print(f"✅ Added '{category}' to categories!")
                else:
                    continue
            
            description = input("Enter description: ").strip()
            if not description:
                print("❌ Description cannot be empty!")
                continue
            
            amount = input("Enter amount: $").strip()
            success, message = tracker.add_expense(category, description, amount)
            
            if success:
                print(f"✅ {message}")
            else:
                print(f"❌ {message}")
        
        elif choice == '2':
            print(f"\n📋 All Expenses")
            expenses = tracker.get_expenses()
            tracker.display_expenses(expenses)
        
        elif choice == '3':
            try:
                days = int(input("Show expenses from last how many days? (default 7): ") or "7")
                print(f"\n🔍 Expenses from Last {days} Days")
                expenses = tracker.get_expenses(days)
                tracker.display_expenses(expenses)
            except ValueError:
                print("❌ Invalid number of days!")
        
        elif choice == '4':
            print(f"\n📊 Category Summary (All Time)")
            tracker.display_category_summary()
        
        elif choice == '5':
            print(f"\n📅 Monthly Summary (Last 30 Days)")
            tracker.display_category_summary(30)
        
        elif choice == '6':
            tracker.display_monthly_breakdown()
        
        elif choice == '7':
            print(f"\n🗑️  Delete Expenses by Category")
            print("Available categories:", ", ".join(tracker.categories))
            category = input("Enter category to delete: ").strip().title()
            
            if not category:
                print("❌ Category cannot be empty!")
                continue
            
            confirm = input(f"⚠️  Delete ALL expenses in '{category}' category? (y/n): ").lower()
            if confirm.startswith('y'):
                success, message = tracker.delete_expenses_by_category(category)
                if success:
                    print(f"✅ {message}")
                else:
                    print(f"❌ {message}")
            else:
                print("🚫 Deletion cancelled.")
        
        elif choice == '8':
            print(f"\n💡 Smart Spending Tips")
            print("=" * 40)
            print("🎯 Set a monthly budget for each category")
            print("📱 Track expenses daily, not weekly")
            print("🛒 Review your spending patterns monthly")
            print("💰 Try the 50/30/20 rule: 50% needs, 30% wants, 20% savings")
            print("🔍 Look for recurring subscriptions you don't use")
            print("🍽️  Cook at home more to reduce food expenses")
            print("🚗 Consider carpooling or public transport")
            print("🎁 Set aside money for unexpected expenses")
        
        elif choice == '9':
            print(f"\n💾 Data saved to '{tracker.filename}'")
            print("📊 You can open this file in Excel for further analysis")
            print("👋 Thank you for using Expense Tracker!")
            print("💪 Keep tracking those expenses!")
            break
        
        else:
            print("❌ Invalid option! Please choose 1-9.")

if __name__ == "__main__":
    expense_tracker_app()