
import requests
import json
import os
import time
from datetime import datetime
from logger import logger

API_URL = "https://api.mfapi.in/mf"


def fetch_nav(scheme_code):

    output_dir = "data/raw/nav"
    os.makedirs(output_dir, exist_ok=True)

    output_file = os.path.join(
        output_dir, f"{scheme_code}.json"
    )

    logger.info(f"Processing scheme: {scheme_code}")

    try:
        response = requests.get(
            f"{API_URL}/{scheme_code}",
            timeout=30
        )
        response.raise_for_status()

        new_data = response.json()

        if new_data.get("status") != "SUCCESS":
            raise ValueError("API returned unsuccessful status")

        new_records = new_data.get("data", [])

        if not isinstance(new_records, list):
            raise ValueError("Invalid NAV data format")

        # Read existing records
        if os.path.exists(output_file):
            with open(output_file, "r", encoding="utf-8") as file:
                old_data = json.load(file)

            old_records = old_data.get("data", [])
        else:
            old_records = []

        # Identify existing dates
        existing_dates = {
            record["date"] for record in old_records
        }

        # Identify new records
        incremental_records = [
            record for record in new_records
            if record["date"] not in existing_dates
        ]

        # Merge records
        combined_records = old_records + incremental_records

        # Remove duplicates
        unique_records = {
            record["date"]: record
            for record in combined_records
        }

        # Sort newest first
        sorted_records = sorted(
            unique_records.values(),
            key=lambda record: datetime.strptime(
                record["date"], "%d-%m-%Y"
            ),
            reverse=True
        )

        output_data = {
            "meta": new_data.get("meta", {}),
            "data": sorted_records,
            "status": "SUCCESS"
        }

        with open(output_file, "w", encoding="utf-8") as file:
            json.dump(
                output_data,
                file,
                indent=4,
                ensure_ascii=False
            )

        logger.info(
            f"Scheme {scheme_code}: "
            f"Previous={len(old_records)}, "
            f"New={len(incremental_records)}, "
            f"Total={len(sorted_records)}"
        )

        return {
            "success": True,
            "new_records": len(incremental_records)
        }

    except Exception as error:
        logger.exception(
            f"Failed to process scheme {scheme_code}: {error}"
        )

        return {
            "success": False,
            "new_records": 0
        }


def fetch_all_schemes():

    schemes_file = "data/raw/schemes.json"

    with open(schemes_file, "r", encoding="utf-8") as file:
        schemes = json.load(file)

    schemes = schemes[:5]

    total_schemes = len(schemes)
    successful_schemes = 0
    failed_schemes = 0
    total_new_records = 0

    logger.info("Starting NAV ingestion pipeline")

    for scheme in schemes:

        result = fetch_nav(scheme["schemeCode"])

        if result["success"]:
            successful_schemes += 1
        else:
            failed_schemes += 1

        total_new_records += result["new_records"]

        time.sleep(1)

    # Final summary
    logger.info("========== INGESTION SUMMARY ==========")
    logger.info(f"Total schemes processed: {total_schemes}")
    logger.info(f"Successful schemes: {successful_schemes}")
    logger.info(f"Failed schemes: {failed_schemes}")
    logger.info(f"New NAV records added: {total_new_records}")

    if failed_schemes == 0:
        logger.info("Pipeline status: SUCCESS")
    else:
        logger.warning("Pipeline status: COMPLETED WITH ERRORS")

    logger.info("========================================")


if __name__ == "__main__":
    fetch_all_schemes()
