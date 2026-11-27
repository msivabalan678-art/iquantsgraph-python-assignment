import requests
import csv
import logging
from pathlib import Path
from datetime import datetime


# 1. Get the current folder path

BASE_DIR = Path(__file__).resolve().parent


# 2. Define file paths

INPUT_FILE = BASE_DIR / "ips.txt"
OUTPUT_FILE = BASE_DIR / "ip_locations.csv"
LOG_FILE = BASE_DIR / "ip_lookup.log"


# 3. Configure logging

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    force=True
)


# 4. Read IP addresses from text file

def read_ips():

    with open(INPUT_FILE, "r") as file:

        ips = [
            line.strip()
            for line in file
            if line.strip()
        ]

    return ips


# 5. Get city using API

def get_city(ip):

    url = f"https://ipinfo.io/{ip}/geo"

    try:

        response = requests.get(url, timeout=10)

        status_code = response.status_code

        response.raise_for_status()

        data = response.json()

        city = data.get("city")

        if not city:

            logging.info(
                f"IP: {ip} | HTTP Status: {status_code} | Error: City field missing"
            )

            return "Unknown"

        logging.info(
            f"IP: {ip} | HTTP Status: {status_code} | City: {city}"
        )

        return city

    except requests.exceptions.Timeout:

        logging.error(
            f"IP: {ip} | HTTP Status: Timeout | Error: Request timed out"
        )

        return "Unknown"

    except requests.exceptions.HTTPError:

        logging.error(
            f"IP: {ip} | HTTP Status: {response.status_code} | Error: HTTP request failed"
        )

        return "Unknown"

    except requests.exceptions.RequestException as error:

        logging.error(
            f"IP: {ip} | HTTP Status: N/A | Error: {error}"
        )

        return "Unknown"

    except ValueError:

        logging.error(
            f"IP: {ip} | HTTP Status: {status_code} | Error: Invalid JSON response"
        )

        return "Unknown"


# 6. Write results into CSV

def write_csv(results):

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow(["ip", "city"])

        writer.writerows(results)


# 7. Main function

def main():

    ips = read_ips()

    results = []

    for ip in ips:

        print(f"Processing IP: {ip}")

        city = get_city(ip)

        results.append([ip, city])

        print(f"City: {city}")

    write_csv(results)

    print("\nProcessing completed!")

    print(f"Total IPs processed: {len(ips)}")

    print("CSV saved: ip_locations.csv")

    print("Log saved: ip_lookup.log")


# 8. Execute program

if __name__ == "__main__":

    main()