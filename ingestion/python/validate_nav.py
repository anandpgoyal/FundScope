
from logger import logger
import json
import os
from datetime import datetime

NAV_DIR = "data/raw/nav"


def validate_nav_file(file_path):

    logger.info(f"\nValidating: {file_path}")

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    records = data.get("data", [])

    valid_records = []
    errors = []

    seen_dates = set()

    for record in records:

        nav_date = record.get("date")
        nav_value = record.get("nav")

        # Check 1: Validate date
        try:
            datetime.strptime(nav_date, "%d-%m-%Y")
        except (ValueError, TypeError):
            errors.append(f"Invalid date: {nav_date}")
            continue

        # Check 2: Validate NAV value
        try:
            nav = float(nav_value)

            if nav <= 0:
                errors.append(f"Invalid NAV value: {nav_value}")
                continue

        except (ValueError, TypeError):
            errors.append(f"Non-numeric NAV: {nav_value}")
            continue

        # Check 3: Check duplicate dates
        if nav_date in seen_dates:
            errors.append(f"Duplicate date: {nav_date}")
            continue

        seen_dates.add(nav_date)
        valid_records.append(record)

    logger.info(f"Total records: {len(records)}")
    logger.info(f"Valid records: {len(valid_records)}")
    logger.info(f"Errors found: {len(errors)}")

    for error in errors[:10]:
        logger.error(error)

    return len(errors) == 0


def validate_all_files():

    files = [
        file for file in os.listdir(NAV_DIR)
        if file.endswith(".json")
    ]

    for filename in files:

        file_path = os.path.join(NAV_DIR, filename)

        validate_nav_file(file_path)


if __name__ == "__main__":
    validate_all_files()
