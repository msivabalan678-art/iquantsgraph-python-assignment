import sqlite3
from datetime import datetime


# ==========================================
# DATABASE CONFIGURATION
# ==========================================

DB_NAME = "expenses.db"

CATEGORIES = ["Food", "Travel", "Bills", "Entertainment"]

MONTHLY_BUDGET = 4000


# ==========================================
# PART 1: CREATE DATABASE TABLE
# ==========================================

def create_table():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            title TEXT NOT NULL,

            category TEXT NOT NULL,

            amount REAL NOT NULL CHECK(amount > 0),

            expense_date TEXT NOT NULL

        )
    """)

    conn.commit()

    conn.close()

    print("Database table created successfully.")


# ==========================================
# PART 2: ADD EXPENSE
# ==========================================

def add_expense(title, category, amount, expense_date):

    # Validate amount

    if amount <= 0:

        print("Amount must be greater than 0")

        return

    # Validate category
 


    if category not in CATEGORIES:

        print("Invalid category")

        return

    # Validate date

    try:

        datetime.strptime(expense_date, "%Y-%m-%d")

    except ValueError:

        print("Date must be in YYYY-MM-DD format")

        return

    # Connect database

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    # Insert expense

    cursor.execute("""

        INSERT INTO expenses
        (title, category, amount, expense_date)

        VALUES (?, ?, ?, ?)

    """, (title, category, amount, expense_date))

    conn.commit()

    conn.close()

    print("Expense added successfully!")

    # Monthly budget checking

    year_month = expense_date[:7]

    total = monthly_total(year_month)

    if total > MONTHLY_BUDGET:

        exceeded = total - MONTHLY_BUDGET

        print(
            f"Warning: Budget exceeded by ₹{exceeded} "
            f"for {year_month}"
        )


# ==========================================
# PART 3: VIEW ALL EXPENSES
# ==========================================

def view_expenses():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""

        SELECT * FROM expenses

        ORDER BY expense_date ASC

    """)

    records = cursor.fetchall()

    conn.close()

    if not records:

        print("No expenses found.")

        return

    print("\n========== ALL EXPENSES ==========")

    print("ID | Date | Title | Category | Amount")

    for row in records:

        print(
            row[0],
            row[4],
            row[1],
            row[2],
            f"₹{row[3]}"
        )


# ==========================================
# PART 4: EXPENSES BY CATEGORY
# ==========================================

def expenses_by_category(category):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""

        SELECT * FROM expenses

        WHERE category = ?

        ORDER BY expense_date ASC

    """, (category,))

    records = cursor.fetchall()

    conn.close()

    if not records:

        print("No expenses found in this category.")

        return

    print(f"\nExpenses under {category}")

    for row in records:

        print(
            row[0],
            row[4],
            row[1],
            f"₹{row[3]}"
        )


# ==========================================
# PART 5: CATEGORY SUMMARY
# ==========================================

def category_summary():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    # SQL GROUP BY

    cursor.execute("""

        SELECT category, SUM(amount)

        FROM expenses

        GROUP BY category

        ORDER BY SUM(amount) DESC

    """)

    records = cursor.fetchall()

    # Calculate grand total

    cursor.execute("""

        SELECT SUM(amount)

        FROM expenses

    """)

    result = cursor.fetchone()

    grand_total = result[0] if result[0] is not None else 0

    conn.close()

    print("\n========== CATEGORY SUMMARY ==========")

    for row in records:

        print(f"{row[0]} : ₹{row[1]}")

    print("--------------------------------------")

    print(f"Grand Total : ₹{grand_total}")


# ==========================================
# PART 6: MONTHLY TOTAL
# ==========================================

def monthly_total(year_month):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""

        SELECT SUM(amount)

        FROM expenses

        WHERE expense_date LIKE ?

    """, (year_month + "%",))

    result = cursor.fetchone()

    conn.close()

    if result[0] is None:

        return 0

    return result[0]


# ==========================================
# PART 7: UPDATE EXPENSE
# ==========================================

def update_amount(expense_id, new_amount):

    if new_amount <= 0:

        print("Amount must be greater than 0")

        return

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""

        UPDATE expenses

        SET amount = ?

        WHERE id = ?

    """, (new_amount, expense_id))

    conn.commit()

    if cursor.rowcount == 0:

        print(f"No expense found with ID {expense_id}")

    else:

        print(
            f"Expense {expense_id} updated to ₹{new_amount}"
        )

    conn.close()


# ==========================================
# PART 8: DELETE EXPENSE
# ==========================================

def delete_expense(expense_id):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""

        DELETE FROM expenses

        WHERE id = ?

    """, (expense_id,))

    conn.commit()

    if cursor.rowcount == 0:

        print(f"No expense found with ID {expense_id}")

    else:

        print(f"Expense {expense_id} deleted")

    conn.close()


# ==========================================
# PART 9: INSERT SAMPLE DATA
# ==========================================

def seed_sample_data():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM expenses")

    count = cursor.fetchone()[0]

    conn.close()

    # Insert sample records only if table is empty

    if count == 0:

        sample_data = [

            ("Groceries", "Food", 1200, "2026-11-02"),

            ("Bus pass", "Travel", 800, "2026-11-03"),

            ("Pizza", "Food", 450, "2026-11-10"),

            ("Electricity bill", "Bills", 1500, "2026-11-12"),

            ("Movie", "Entertainment", 300, "2026-11-15"),

            ("Taxi", "Travel", 350, "2026-10-28"),

            ("Internet", "Bills", 700, "2026-10-30")

        ]

        for expense in sample_data:

            add_expense(*expense)

        print("\nSample data inserted successfully.")


# ==========================================
# PART 10: MAIN MENU
# ==========================================

def main():

    create_table()

    seed_sample_data()

    while True:

        print("\n========== EXPENSE TRACKER ==========")

        print("1. Add expense")

        print("2. View all expenses")

        print("3. View by category")

        print("4. Category summary")

        print("5. Monthly total")

        print("6. Update amount")

        print("7. Delete expense")

        print("8. Exit")

        choice = input("\nEnter your choice: ")

        try:

            if choice == "1":

                title = input("Enter expense title: ")

                print("Categories:", CATEGORIES)

                category = input("Enter category: ")

                amount = float(input("Enter amount: "))

                expense_date = input(
                    "Enter date (YYYY-MM-DD): "
                )

                add_expense(
                    title,
                    category,
                    amount,
                    expense_date
                )

            elif choice == "2":

                view_expenses()

            elif choice == "3":

                category = input("Enter category: ")

                expenses_by_category(category)

            elif choice == "4":

                category_summary()

            elif choice == "5":

                month = input("Enter month (YYYY-MM): ")

                total = monthly_total(month)

                print(f"Total expenses for {month}: ₹{total}")

            elif choice == "6":

                expense_id = int(input("Enter expense ID: "))

                new_amount = float(
                    input("Enter new amount: ")
                )

                update_amount(expense_id, new_amount)

            elif choice == "7":

                expense_id = int(input("Enter expense ID: "))

                delete_expense(expense_id)

            elif choice == "8":

                print("Thank you for using Expense Tracker!")

                break

            else:

                print("Invalid option. Please try again.")

        except ValueError:

            print("Invalid input. Please enter the correct value.")


# ==========================================
# PROGRAM ENTRY POINT
# ==========================================

if __name__ == "__main__":

    main()