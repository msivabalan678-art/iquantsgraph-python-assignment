# Task 2 – IP Geolocation & Logging

## 📌 Project Overview

This project is a Python-based IP Geolocation and Logging application developed as part of the IQuantsGraph Python Assignment.

The application reads multiple IP addresses from a text file, retrieves their geographical location using the IPinfo API, and stores the results in a CSV file.

It also maintains a log file to record API request details, successful responses, and errors.

## 🎯 Objectives

- Read multiple IP addresses from a text file.
- Fetch geographical information using a REST API.
- Extract city information from JSON responses.
- Handle API errors and request timeouts.
- Store IP addresses and their corresponding cities in a CSV file.
- Maintain execution logs for monitoring and debugging.

## 🛠️ Technologies Used

- **Python 3** – Core programming language.
- **Requests** – API communication and HTTP requests.
- **CSV** – Storing geographical information.
- **Logging** – Recording application activities and errors.
- **Pathlib** – Managing file paths.
- **IPinfo API** – Retrieving IP geolocation information.

## 📂 Project Structure

```text
task2-iplookup/
│
├── ip_lookup.py
├── ips.txt
├── ip_locations.csv
├── ip_lookup.log
└── README.md
```

| File | Description |
|---|---|
| `ip_lookup.py` | Main Python application |
| `ips.txt` | Input file containing IP addresses |
| `ip_locations.csv` | Output file containing IP addresses and cities |
| `ip_lookup.log` | Log file containing execution details |
| `README.md` | Project documentation |

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/msivabalan678-art/iquantsgraph-python-assignment.git
```

### 2. Navigate to Task 2

```bash
cd iquantsgraph-python-assignment/task2-iplookup
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install Required Library

```bash
pip install requests
```

## ▶️ How to Run

Execute the following command:

```bash
python ip_lookup.py
```

The application will:

1. Read IP addresses from `ips.txt`.
2. Send HTTP GET requests to the IPinfo API.
3. Extract city information from JSON responses.
4. Handle request errors and timeouts.
5. Store the results in `ip_locations.csv`.
6. Record execution details in `ip_lookup.log`.

## 📥 Input Example

The `ips.txt` file contains IP addresses, with one IP address per line.

```text
121.127.64.72
162.43.143.200
77.214.254.242
57.166.175.50
62.111.224.144
```

## 📤 Expected Output

### 1. Console Output

```text
Processing IP: 77.214.254.242
City: Aalborg

Processing completed!

Total IPs processed: 5
CSV saved: ip_locations.csv
Log saved: ip_lookup.log
```

*Note: The city names and HTTP results depend on the actual API responses.*

### 2. CSV Output

The application generates `ip_locations.csv`.

Example:

| IP | City |
|---|---|
| 77.214.254.242 | Aalborg |
| 121.127.64.72 | Unknown |
| 162.43.143.200 | Unknown |

### 3. Log Output

The application generates `ip_lookup.log` to record API activities.

Example:

```text
2026-11-27 10:30:00 - IP: 77.214.254.242 | HTTP Status: 200 | City: Aalborg
2026-11-27 10:30:01 - IP: 121.127.64.72 | HTTP Status: Timeout | Error: Request timed out
```

## 🔑 Key Python Concepts Implemented

| Concept | Application |
|---|---|
| Variables | Storing file paths and API responses |
| Functions | Organizing application logic |
| Lists | Storing IP addresses and results |
| List Comprehension | Reading and filtering input lines |
| Dictionaries | Processing JSON responses |
| File Handling | Reading input and writing output |
| REST API | Communicating with IPinfo |
| HTTP GET | Retrieving geographical information |
| JSON | Processing API responses |
| Exception Handling | Managing API failures |
| CSV | Exporting results |
| Logging | Recording execution details |
| Pathlib | Managing file locations |

## ⚠️ Error Handling

The application handles the following errors:

- **Timeout:** When an API request takes too long.
- **HTTP Error:** When the server returns an unsuccessful HTTP status.
- **Request Exception:** When network or connection errors occur.
- **Value Error:** When the API response contains invalid JSON.

Failed lookups return `Unknown`, allowing the application to continue processing other IP addresses.

## 💡 Real-World Applications

IP geolocation and logging are useful in:

- Fraud detection and financial transaction monitoring.
- Security monitoring and suspicious login analysis.
- Network activity monitoring.
- Geographic analysis of application users.
- Backend application debugging and monitoring.

**Note:** IP geolocation provides approximate geographical information and does not identify a user's exact physical location.

## 👨‍💻 Author

**Sivabalan M**

Computer Science Engineering Student

GitHub: https://github.com/msivabalan678-art

---

**Developed as part of the IQuantsGraph Python Assignment.**
