from datetime import datetime, timedelta
from decimal import Decimal, InvalidOperation


# 1. Collect user inputs
def get_user_inputs():

    try:
        name = input("Enter your name: ").strip()

        if not name:
            raise ValueError("Name cannot be empty.")

        card = Decimal(input("Enter card balance: "))
        wallet = Decimal(input("Enter wallet balance: "))
        meals = Decimal(input("Enter cost of one meal: "))
        travel = Decimal(input("Enter one-way travel cost: "))
        days = int(input("Enter number of office days: "))

        start_date_text = input("Enter start date (dd/mm/yyyy): ")

        start_date = datetime.strptime(
            start_date_text, "%d/%m/%Y"
        )

        # Validate money values
        if card < 0 or wallet < 0 or meals < 0 or travel < 0:
            raise ValueError("Money values cannot be negative.")

        if days <= 0:
            raise ValueError("Number of office days must be positive.")

        return name, card, wallet, meals, travel, days, start_date

    except (ValueError, InvalidOperation):
        raise ValueError(
            "Invalid input. Enter valid numbers and use dd/mm/yyyy for the date."
        )


# 2. Perform calculations
def calculate_expenses(card, wallet, meals, travel, days, start_date):

    total_travel = travel * days

    total_meals = meals * days

    remaining_card = card - total_travel

    remaining_wallet = wallet - total_meals

    end_date = start_date + timedelta(days=days - 1)

    return (
        total_travel,
        total_meals,
        remaining_card,
        remaining_wallet,
        end_date
    )


# 3. Display results
def display_results(
    name, card, wallet, meals, travel,
    days, start_date, results
):

    (
        total_travel,
        total_meals,
        remaining_card,
        remaining_wallet,
        end_date
    ) = results

    print("\n========== OFFICE COMMUTE SUMMARY ==========")

    print(f"Employee Name: {name}")

    print(f"Office Days: {days}")

    print(f"Start Date: {start_date.strftime('%d/%m/%Y')}")

    print(f"End Date: {end_date.strftime('%d/%m/%Y')}")

    print("\n--------------- EXPENSE DETAILS ---------------")

    print(f"Daily Travel Cost: Rs. {travel:.2f}")

    print(f"Total Travel Cost: Rs. {total_travel:.2f}")

    print(f"Daily Meal Cost: Rs. {meals:.2f}")

    print(f"Total Meal Cost: Rs. {total_meals:.2f}")

    print("\n--------------- BALANCE DETAILS ---------------")

    print(f"Initial Card Balance: Rs. {card:.2f}")

    print(f"Remaining Card Balance: Rs. {remaining_card:.2f}")

    print(f"Initial Wallet Balance: Rs. {wallet:.2f}")

    print(f"Remaining Wallet Balance: Rs. {remaining_wallet:.2f}")

    print("\n--------------- BALANCE CHECK ---------------")

    if remaining_card < 0:
        print(
            f"Insufficient card balance by Rs. {abs(remaining_card):.2f}"
        )
    else:
        print("Card balance is sufficient.")

    if remaining_wallet < 0:
        print(
            f"Insufficient wallet balance by Rs. {abs(remaining_wallet):.2f}"
        )
    else:
        print("Wallet balance is sufficient.")

    print("\n==============================================")


# 4. Main function
def main():

    try:

        inputs = get_user_inputs()

        name, card, wallet, meals, travel, days, start_date = inputs

        results = calculate_expenses(
            card, wallet, meals, travel, days, start_date
        )

        display_results(
            name, card, wallet, meals, travel,
            days, start_date, results
        )

    except ValueError as error:

        print(f"\nError: {error}")


# 5. Execute program
if __name__ == "__main__":

    main()