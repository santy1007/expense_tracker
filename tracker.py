import json
import datetime


class ExpenseTracker:
    def __init__(self, file="expenses.json"):
        self.file = file
        self.expenses = []                     # list of expense dicts
        self.load()                            # load old expenses at start

    def load(self):
        try:
            with open(self.file, "r") as f:
                self.expenses = json.load(f)               # BLANK 1: load or dump?
        except FileNotFoundError:
            self.expenses = []
        except json.JSONDecodeError:
            print("⚠️ Expense file is broken. Starting fresh.")
            self.expenses = []

    def save(self):
        with open(self.file, "w") as f:                 # BLANK 3: which mode?
            json.dump(self.expenses, f, indent=4)

    def add_expense(self, amount, category, note):         # BLANK 4: first parameter?
        expense = {
            "date": str(datetime.date.today()),
            "amount": amount,
            "category": category,
            "note": note,
        }
        self.expenses.append(expense)
        self.save()                                        # save after every change

    def show_all(self):
        if len(self.expenses) == 0:
            print("No expenses yet.")
            return
        for number, e in enumerate(self.expenses, 1):
            print(f"{number}. {e['date']} | {e['category']:<10} | ₹{e['amount']:>8.2f} | {e['note']}")

    def get_total(self):
        total = 0
        for e in self.expenses:
            total += e["amount"]                           # BLANK 5: which key?
        return total

    def total_by_category(self):
        totals = {}
        for e in self.expenses:
            category = e["category"]
            totals[category] = totals.get(category, 0) + e["amount"]   # BLANK 6: default value?
        return totals

    def delete_expense(self, number):
        if number < 1 or number > len(self.expenses):
            raise IndexError("No expense with that number")
        removed = self.expenses.pop(number - 1)            # user says 1, list index is 0
        self.save()
        return removed

    def monthly_budget(self, budget):
        if budget <= 0:
            return None
        return self.get_total() - budget

    def biggest_expenses(self, top=3):
        sorted_list = sorted(self.expenses, key=lambda x: x["amount"], reverse=True)
        return sorted_list[:top]
    
    def search_by_category(self, category):
        results = []
        for e in self.expenses:
            if e["category"].lower() == category.lower():
                results.append(e)
        return results


if __name__ == "__main__":
    t = ExpenseTracker("test_expenses.json")
    t.add_expense(100, "Food", "test")
    print(t.get_total())