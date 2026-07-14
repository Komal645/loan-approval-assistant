"""
Main ETL Pipeline

This script runs the complete ETL process:
1. Extract
2. Transform
3. Load
"""

import logging

from extract import DATA_FILE, extract_loan_data
from transform import transform_loan_data
from load import get_connection, insert_data

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger(__name__)


def main():
    logger.info("========== ETL PIPELINE STARTED ==========")

    # Step 1 - Extract
    raw_df = extract_loan_data(DATA_FILE)

    # Step 2 - Transform
    cleaned_df = transform_loan_data(raw_df)

    # Step 3 - Load
    connection = get_connection()
    insert_data(connection, cleaned_df)
    connection.close()

    logger.info("========== ETL PIPELINE COMPLETED ==========")


if __name__ == "__main__":
    main()