FundScope - Mutual Fund Analytics Platform

FundScope is a personal data engineering project that I am building to understand how real-world data pipelines work.

The main idea is to collect Indian mutual fund data, process it using Python and Scala Spark, and eventually build an analytics platform where users can explore mutual fund schemes and their performance.

I'm building this step by step and trying to understand each part instead of just making everything work.

Technologies Used

- Python
- Scala
- Apache Spark
- SBT
- Git and GitHub

Data Source

Currently using "MFAPI" (https://www.mfapi.in/) to fetch mutual fund scheme details and historical NAV data.

What I have done so far

1. Scheme Data Ingestion

Created a Python script to fetch the mutual fund scheme list from MFAPI and store it in a JSON file.

2. NAV Data Ingestion

Created another script to fetch historical NAV data for individual schemes. Each scheme is stored in a separate JSON file.

3. Incremental Loading

Added a basic incremental loading logic. Whenever the script runs again, it checks the dates already present in the existing file and adds only the records with new dates.

4. Data Validation

Added checks for:

- Valid NAV dates
- Numeric and positive NAV values
- Duplicate dates

5. Logging

Created a common logger to maintain pipeline logs. It records information, warnings and errors in a separate log file.

6. Spark Setup

Configured Scala and Apache Spark locally and tested Spark by creating and displaying a DataFrame.

Project Structure

FundScope/
│
├── ingestion/
│   └── python/
│       ├── fetch_schemes.py
│       ├── fetch_nav.py
│       ├── validate_nav.py
│       ├── logger.py
│       └── test_logger.py
│
├── data/
│   └── raw/
│       ├── schemes.json
│       └── nav/
│
├── logs/
│   └── ingestion.log
│
├── src/
│   └── main/
│       └── scala/
│           ├── Main.scala
│           └── utils/
│               └── SparkSessionUtil.scala
│
├── build.sbt
└── README.md

How to Run

Run these commands from the main FundScope folder.

Fetch scheme details:

python ingestion/python/fetch_schemes.py

Fetch NAV data:

python ingestion/python/fetch_nav.py

Validate NAV data:

python ingestion/python/validate_nav.py

What's next?

Things I plan to work on:

- Connecting AWS S3 for storing raw data
- Processing NAV data using Scala and Spark
- Converting processed data into Parquet format
- Using SQL and Athena for analytics
- Building a backend using FastAPI
- Creating a frontend dashboard
- Automating the complete pipeline

This project is still under development. I'll keep updating it as I add more features. 