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
    print("6. Exit")


def main():
    tracker = ExpenseTracker()                    # create the object
    print(f"Loaded {len(tracker.expenses)} expenses")

    while True:
        show_menu()
        choice = input("Choose (1-6): ").strip()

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
                print(f"🗑️ Deleted: {removed['note']} (₹{removed['amount']})")
            except (ValueError, IndexError):          # catch 2 errors at once!
                print("❌ Invalid number")

        elif choice == "6":
            print("Bye! Your expenses are saved. 👋")
            break                              # BLANK 11: leave the loop

        else:
            print("❌ Choose 1 to 6")


if __name__ == "__main__":
    main()