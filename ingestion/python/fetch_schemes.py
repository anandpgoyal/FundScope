
import requests
import json
import os

API_URL = "https://api.mfapi.in/mf"


def fetch_schemes():
    print("Fetching mutual fund schemes...")

    # Call the MFAPI
    response = requests.get(API_URL, timeout=30)
    response.raise_for_status()

    # Convert API response into Python data
    schemes = response.json()

    print(f"Total schemes fetched: {len(schemes)}")

    # Create raw data directory
    output_dir = "data/raw"
    os.makedirs(output_dir, exist_ok=True)

    # Save data as JSON
    output_file = os.path.join(output_dir, "schemes.json")

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(schemes, file, indent=4, ensure_ascii=False)

    print(f"Data saved successfully: {output_file}")


if __name__ == "__main__":
    fetch_schemes()
