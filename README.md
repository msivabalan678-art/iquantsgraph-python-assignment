# Task 1 – Revenue Analysis Using Python

## Project Overview

This project is developed as part of the Backend Developer Intern (Python | FastAPI) technical assignment for **IQuantsGraph Pvt Ltd**.

The objective is to analyze revenue data, filter revenue-related records, identify payment methods, calculate total revenue, and visualize revenue distribution using Python.

## Technologies Used

- Python 3
- Matplotlib
- VS Code
- Git & GitHub

## Project Structure

```text
iquantsgraph-python-assignment/
│
├── README.md
│
└── task1-revenue/
    ├── revenue.py
    └── revenue_plot.png
```

## Features

### 1. Revenue Data Management
- Stores revenue information using Python dictionaries.
- Maintains revenue IDs and corresponding amounts.

### 2. Revenue Type Mapping
- Maps revenue IDs to payment method names.
- Identifies associated banks and payment sources.
- Handles unknown revenue IDs.

### 3. Revenue Filtering
- Uses dictionary comprehension to filter revenue entries.
- Extracts records whose keys start with `Rev`.

### 4. Total Revenue Calculation
- Uses Python's built-in `sum()` function.
- Calculates the total revenue from filtered records.

### 5. Payment Method Identification
- Uses a custom function to retrieve payment method names.
- Uses nested dictionaries and the `.get()` method.

### 6. Revenue Visualization
- Uses Matplotlib to generate a bar chart.
- Displays revenue values for each payment method.
- Saves the generated chart as `revenue_plot.png`.

## Python Concepts Demonstrated

| Concept | Usage |
|---|---|
| Variables | Storing revenue data |
| Dictionaries | Managing revenue records |
| Nested Dictionaries | Storing payment information |
| Functions | Retrieving payment names |
| Dictionary Methods | `.get()`, `.items()`, `.values()` |
| For Loops | Iterating through records |
| Conditional Statements | Filtering revenue IDs |
| Dictionary Comprehension | Filtering revenue data |
| List Comprehension | Generating payment names |
| Built-in Functions | `sum()`, `list()` |
| String Methods | `startswith()` |
| Matplotlib | Revenue visualization |

## Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/msivabalan678-art/iquantsgraph-python-assignment.git
```

### Step 2: Navigate to the Project

```bash
cd iquantsgraph-python-assignment
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Required Library

```bash
pip install matplotlib
```

### Step 6: Run the Program

```bash
python task1-revenue/revenue.py
```

## Expected Output

```text
Total revenue: 1181.170
Plot saved to: revenue_plot.png
```

The program also generates a revenue visualization image named `revenue_plot.png` inside the `task1-revenue` folder.

## Author

**Sivabalan M**

Computer Science Engineering Student

## Assignment Details

- **Company:** IQuantsGraph Pvt Ltd
- **Position:** Backend Developer Intern
- **Technology:** Python
- **Assignment:** Task 1 – Revenue Analysis# Task 1 – Revenue Analysis Using Python

## Project Overview

This project is developed as part of the Backend Developer Intern (Python | FastAPI) technical assignment for **IQuantsGraph Pvt Ltd**.

The objective is to analyze revenue data, filter revenue-related records, identify payment methods, calculate total revenue, and visualize revenue distribution using Python.

## Technologies Used

- Python 3
- Matplotlib
- VS Code
- Git & GitHub

## Project Structure

```text
iquantsgraph-python-assignment/
│
├── README.md
│
└── task1-revenue/
    ├── revenue.py
    └── revenue_plot.png
```

## Features

### 1. Revenue Data Management
- Stores revenue information using Python dictionaries.
- Maintains revenue IDs and corresponding amounts.

### 2. Revenue Type Mapping
- Maps revenue IDs to payment method names.
- Identifies associated banks and payment sources.
- Handles unknown revenue IDs.

### 3. Revenue Filtering
- Uses dictionary comprehension to filter revenue entries.
- Extracts records whose keys start with `Rev`.

### 4. Total Revenue Calculation
- Uses Python's built-in `sum()` function.
- Calculates the total revenue from filtered records.

### 5. Payment Method Identification
- Uses a custom function to retrieve payment method names.
- Uses nested dictionaries and the `.get()` method.

### 6. Revenue Visualization
- Uses Matplotlib to generate a bar chart.
- Displays revenue values for each payment method.
- Saves the generated chart as `revenue_plot.png`.

## Python Concepts Demonstrated

| Concept | Usage |
|---|---|
| Variables | Storing revenue data |
| Dictionaries | Managing revenue records |
| Nested Dictionaries | Storing payment information |
| Functions | Retrieving payment names |
| Dictionary Methods | `.get()`, `.items()`, `.values()` |
| For Loops | Iterating through records |
| Conditional Statements | Filtering revenue IDs |
| Dictionary Comprehension | Filtering revenue data |
| List Comprehension | Generating payment names |
| Built-in Functions | `sum()`, `list()` |
| String Methods | `startswith()` |
| Matplotlib | Revenue visualization |

## Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/msivabalan678-art/iquantsgraph-python-assignment.git
```

### Step 2: Navigate to the Project

```bash
cd iquantsgraph-python-assignment
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Required Library

```bash
pip install matplotlib
```

### Step 6: Run the Program

```bash
python task1-revenue/revenue.py
```

## Expected Output

```text
Total revenue: 1181.170
Plot saved to: revenue_plot.png
```

The program also generates a revenue visualization image named `revenue_plot.png` inside the `task1-revenue` folder.

## Author

**Sivabalan M**

Computer Science Engineering Student

## Assignment Details

- **Company:** IQuantsGraph Pvt Ltd
- **Position:** Backend Developer Intern
- **Technology:** Python
- **Assignment:** Task 1 – Revenue Analysis
