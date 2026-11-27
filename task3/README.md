# Task 3 – Office Commute Calculator

## Overview

The Office Commute Calculator is a Python command-line program that calculates an employee's estimated travel and meal expenses for a given number of office days. It also checks whether the available card and wallet balances are sufficient to cover the expenses.

## Features

- Collects employee details and expense information from the user.
- Calculates total travel expenses.
- Calculates total meal expenses.
- Calculates the remaining card and wallet balances.
- Checks whether the available balances are sufficient.
- Calculates the expected end date based on the start date and number of office days.
- Uses `Decimal` for more reliable money calculations.
- Handles invalid input using exception handling.

## Requirements

- Python 3.8 or later
- No external Python packages are required.

## Project Structure

```text
task3/
├── calculator.py
└── README.md
```

> If your folder has a different name, replace `task3` in the commands below with your actual folder name.

## How to Run

1. Open a terminal.
2. Navigate to the project folder.
3. Run the program:

```bash
python calculator.py
```

## Inputs

The program asks the user to enter details such as:

- Employee name
- Initial card balance
- Initial wallet balance
- Daily meal cost
- Daily travel cost
- Number of office days
- Start date

Enter monetary values as numbers and provide the date in the format requested by the program.

## Calculation Logic

- **Total travel cost** = Daily travel cost × Number of office days
- **Total meal cost** = Daily meal cost × Number of office days
- **Remaining card balance** = Initial card balance − Total travel cost
- **Remaining wallet balance** = Initial wallet balance − Total meal cost
- **End date** = Start date + (Number of office days − 1)

The program then reports whether the card and wallet balances are sufficient for the calculated expenses.

## Example

For example, if the user enters:

- Initial card balance: Rs. 2,000
- Initial wallet balance: Rs. 1,000
- Daily meal cost: Rs. 100
- Daily travel cost: Rs. 50
- Number of office days: 5

The calculated expenses are:

- Total travel cost: Rs. 250
- Total meal cost: Rs. 500
- Remaining card balance: Rs. 1,750
- Remaining wallet balance: Rs. 500

The output depends on the values entered by the user.

## Concepts Used

- Python functions and variables
- User input and output
- `Decimal` for monetary calculations
- `datetime` and `timedelta` for date calculations
- Conditional statements
- Exception handling

## Author

Sivabalan M
