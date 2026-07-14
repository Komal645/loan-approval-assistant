"""
Load cleaned loan application data into PostgreSQL.

This is the third step of the ETL pipeline.
"""

import logging
import psycopg2

from extract import DATA_FILE, extract_loan_data
from transform import transform_loan_data

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger(__name__)

DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "loan_db",
    "user": "postgres",
    "password": "postgres123",
}



def get_connection():
    """
    Create and return a PostgreSQL database connection.
    """
    logger.info("Connecting to PostgreSQL...")

    connection = psycopg2.connect(**DB_CONFIG)

    logger.info("Database connection successful.")

    return connection


def insert_data(connection, df):
    """
    Insert cleaned loan records into PostgreSQL.
    """

    logger.info("Starting data insertion...")

    cursor = connection.cursor()

    query = """
    INSERT INTO loan_applications (
        application_id,
        applicant_name,
        age,
        gender,
        marital_status,
        dependents,
        education,
        self_employed,
        employment_years,
        annual_income,
        coapplicant_income,
        loan_amount,
        loan_term_months,
        credit_score,
        credit_history,
        property_area,
        loan_purpose,
        loan_status
    )
    VALUES (
        %s, %s, %s, %s, %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s, %s, %s, %s, %s
    )
    ON CONFLICT (application_id)
DO NOTHING;
    """

    for _, row in df.iterrows():
        cursor.execute(
            query,
            (
                row["application_id"],
                row["applicant_name"],
                row["age"],
                row["gender"],
                row["marital_status"],
                row["dependents"],
                row["education"],
                row["self_employed"],
                row["employment_years"],
                row["annual_income"],
                row["coapplicant_income"],
                row["loan_amount"],
                row["loan_term_months"],
                row["credit_score"],
                row["credit_history"],
                row["property_area"],
                row["loan_purpose"],
                row["loan_status"],
            ),
        )

    connection.commit()

    logger.info("%d records inserted successfully.", len(df))

    cursor.close()


def main():
    """
    Execute the complete ETL Load process.
    """

    logger.info("Load process started.")

    # Step 1: Extract data
    raw_df = extract_loan_data(DATA_FILE)

    # Step 2: Transform data
    cleaned_df = transform_loan_data(raw_df)

    # Step 3: Connect to PostgreSQL
    connection = get_connection()

    # Step 4: Insert data
    insert_data(connection, cleaned_df)

    # Step 5: Close connection
    connection.close()

    logger.info("Database connection closed.")
    logger.info("Load process completed successfully.")


if __name__ == "__main__":
    main()