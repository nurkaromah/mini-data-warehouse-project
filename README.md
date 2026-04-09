# Automated ETL Pipeline: From Raw Transactions to Fact Tables 🚀

This project demonstrates a complete ETL (Extract, Transform, Load) pipeline built with Python and SQL. It automates the process of handling messy transaction data and transforming it into a structured format ready for analysis.

## The Story Behind This Project
This project was a hands-on journey to master:
- **Orchestration**: Managing multiple scripts using a Python master controller.
- **Data Integrity**: Handling duplicate records and messy data using SQL Window Functions (CTEs).
- **Automation**: Deploying a reliable pipeline using Linux Cron Jobs.
- **Environment Management**: Solving path issues and virtual environment dependencies in a headless environment.

## Tech Stack
- **Python**: Master orchestration script.
- **SQLAlchemy**: Database toolkit and Object-Relational Mapper.
- **MySQL/MariaDB**: Data warehouse storage.
- **Linux Cron Job**: Daily scheduling and automation.
- **Pandas**: Initial data generation and processing.

## How it Works
1. **Extract**: Generates 1,000+ dirty transaction records (duplicates, nulls, negative prices).
2. **Transform**: 
   - Cleans data using SQL CTEs.
   - Removes duplicates using `ROW_NUMBER()`.
   - Calculates `total_amount` and maps products to IDs.
3. **Load**: Inserts cleaned data into `dim_products` and `fact_transactions` tables.
4. **Automate**: The entire flow is managed by `run_etl.py` and scheduled via Crontab.

## Project Structure
- `scripts/`: Python core logic (`run_etl.py`, `generate_raw_data.py`, `transform_data.py`).
- `sql/`: SQL transformation logic and schema definitions.
- `etl_run.log`: Automated execution logs.

---
*Next Goal: Scaling this pipeline using PySpark for Big Data processing.*
