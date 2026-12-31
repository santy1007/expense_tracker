from tracker import ExpenseTracker              # BLANK 7: which class do we import?


def get_amount():
    while True:
        try:
            amount = float(input("Amount: ₹"))
        except(ValueError):                        # BLANK 8: float("abc") error?
            print("❌ Numbers only!")
            continue
        if amount <= 0:
            print("❌ Amount must be more than 0")
            continue
        return amount


def show_menu():
    print("\n===== 💰 EXPENSE TRACKER =====")
    print("1. Add expense")
    print("2. Show all expenses")
    print("3. Show total")
    print("4. Total by category")
    print("5. Delete expense")
    print("6. Set monthly budget")
    print("7. Biggest expenses")
    print("8. Search by category")
    print("9. Exit")


def main():
    tracker = ExpenseTracker()                    # create the object
    print(f"Loaded {len(tracker.expenses)} expenses")

    while True:
        show_menu()
        choice = input("Choose (1-9): ").strip()

        if choice == "1":
            amount = get_amount()
            category = input("Category (Food/Travel/Bills/Other): ").strip().title()
            note = input("Note: ").strip()
            tracker.add_expense(amount, category, note)
            print("✅ Expense added!")

        elif choice == "2":
            tracker.show_all()                  # BLANK 9: method that prints all?

        elif choice == "3":
            print(f"💰 Total spent: ₹{tracker.get_total():.2f}")

        elif choice == "4":
            for category, total in tracker.total_by_category().items():   # BLANK 10: dict method for key + value?
                print(f"{category:<10} ₹{total:.2f}")

        elif choice == "5":
            tracker.show_all()
            try:
                number = int(input("Expense number to delete: "))
                removed = tracker.delete_expense(number)
                print(f"🗑️ Deleted: {removed['note']} (₹{removed['amount']:.2f})")
            except (ValueError, IndexError):          # catch 2 errors at once!
                print("❌ Invalid number")

        elif choice == "6":
            try:
                input_budget = float(input("Enter your monthly budget: ₹"))
            except ValueError:
                print("❌ Numbers only!")
                continue
            difference = tracker.monthly_budget(input_budget)
            if difference is None:
                print("❌ Budget must be more than 0")
            elif difference > 0:
                print(f"⚠️ Over budget by ₹{difference:.2f}")
            else:
                print(f"✅ Within budget! ₹{-difference:.2f} left")

        elif choice == "7":
            top = tracker.biggest_expenses()
            if not top:
                print("No expenses yet.")
            else:
                print("🏆 Top 3 biggest expenses:")
                for number, e in enumerate(top, 1):
                    print(f"{number}. {e['category']:<10} | ₹{e['amount']:.2f} | {e['note']}")

        elif choice == "8":
            category = input("Enter category to search: ").strip().title()
            results = tracker.search_by_category(category)
            if results:
                print(f"Expenses in category '{category}':")
                for number, e in enumerate(results, 1):
                    print(f"{number}. {e['date']} | ₹{e['amount']:.2f} | {e['note']}")
            else:
                print(f"No expenses found in category '{category}'.")

        elif choice == "9":
            print("Bye! Your expenses are saved. 👋")
            break  
                                    # BLANK 11: leave the loop
        
        else:
            print("❌ Choose 1 to 9")


if __name__ == "__main__":
    main()