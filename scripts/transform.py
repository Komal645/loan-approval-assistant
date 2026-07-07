"""
Transform raw loan application data into a cleaned, validated DataFrame.

This script is the second step in the ETL pipeline: it consumes the output
from extract.py, applies cleaning rules, validates business constraints,
and returns data ready for loading.
"""

import logging
from pathlib import Path

import pandas as pd

from extract import DATA_FILE, extract_loan_data

# Configure logging so each transformation step is traceable.
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

# Columns that must contain strictly positive numeric values.
INCOME_COLUMN = "annual_income"
LOAN_AMOUNT_COLUMN = "loan_amount"


def normalize_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert all column names to lowercase for consistent downstream processing.

    Standardizing names avoids mismatches when referencing columns in SQL,
    APIs, or later pipeline stages.
    """
    logger.info("Converting column names to lowercase")
    df = df.copy()
    df.columns = df.columns.str.lower()
    return df


def trim_text_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove leading and trailing whitespace from every text column.

    Extra spaces in categorical fields (e.g. loan_status) can cause
    duplicate-looking values that fail joins or group-by operations.
    """
    logger.info("Trimming whitespace from text columns")
    df = df.copy()

    # Select columns stored as strings (object dtype in pandas).
    text_columns = df.select_dtypes(include=["object", "string"]).columns
    for column in text_columns:
        # Strip only real strings; leave nulls and non-string values unchanged.
        df[column] = df[column].apply(
            lambda value: value.strip() if isinstance(value, str) else value
        )

    return df


def remove_duplicate_rows(df: pd.DataFrame) -> pd.DataFrame:
    """
    Drop exact duplicate rows, keeping the first occurrence.

    Duplicates can inflate counts and skew approval-rate metrics if loaded
    into the warehouse without deduplication.
    """
    initial_count = len(df)
    df = df.drop_duplicates(keep="first")
    removed_count = initial_count - len(df)

    logger.info("Removed %d duplicate row(s); %d row(s) remain", removed_count, len(df))
    return df


def find_invalid_financial_records(df: pd.DataFrame) -> pd.DataFrame:
    """
    Identify rows where annual_income or loan_amount are missing or non-positive.

    Loan applications require positive income and loan amounts; zero or negative
    values indicate bad source data and should not enter the cleaned dataset.
    """
    missing_or_non_positive_income = (
        df[INCOME_COLUMN].isna() | (df[INCOME_COLUMN] <= 0)
    )
    missing_or_non_positive_loan = (
        df[LOAN_AMOUNT_COLUMN].isna() | (df[LOAN_AMOUNT_COLUMN] <= 0)
    )

    invalid_mask = missing_or_non_positive_income | missing_or_non_positive_loan
    return df[invalid_mask]


def report_invalid_records(invalid_df: pd.DataFrame) -> None:
    """
    Log and print details for records that failed financial validation.

    Reporting invalid rows helps data engineers trace issues back to the
    source system or upstream extract logic.
    """
    if invalid_df.empty:
        logger.info("No invalid financial records found")
        print("\n--- Invalid Records ---")
        print("None")
        return

    logger.warning("Found %d invalid record(s)", len(invalid_df))
    print("\n--- Invalid Records ---")
    print(invalid_df.to_string(index=False))


def validate_financial_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Filter out rows with invalid annual_income or loan_amount values.

    Returns:
        DataFrame containing only financially valid records.
    """
    logger.info(
        "Validating %s and %s are positive",
        INCOME_COLUMN,
        LOAN_AMOUNT_COLUMN,
    )

    invalid_df = find_invalid_financial_records(df)
    report_invalid_records(invalid_df)

    valid_df = df.drop(index=invalid_df.index)
    logger.info(
        "Retained %d valid record(s) after financial validation",
        len(valid_df),
    )
    return valid_df


def transform_loan_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Apply the full cleaning and validation pipeline to raw loan data.

    Steps run in order: normalize names, trim text, deduplicate,
    then validate financial fields.

    Args:
        df: Raw DataFrame returned from the extract step.

    Returns:
        Cleaned DataFrame ready for the load step.
    """
    logger.info("Starting transformation on %d row(s)", len(df))

    df = normalize_column_names(df)
    df = trim_text_columns(df)
    df = remove_duplicate_rows(df)
    df = validate_financial_columns(df)

    logger.info("Transformation complete; returning %d cleaned row(s)", len(df))
    return df


def main() -> pd.DataFrame:
    """Run extract → transform and display a preview of the cleaned data."""
    logger.info("Transform script started")

    if not DATA_FILE.exists():
        logger.error("Data file not found: %s", DATA_FILE)
        raise FileNotFoundError(f"Expected data file at {DATA_FILE}")

    # Read the DataFrame produced by the extract step.
    raw_df = extract_loan_data(DATA_FILE)
    cleaned_df = transform_loan_data(raw_df)

    print("\n--- Cleaned Data (First 5 Rows) ---")
    print(cleaned_df.head())

    print("\n--- Cleaned Dataset Shape ---")
    print(f"Rows: {cleaned_df.shape[0]}, Columns: {cleaned_df.shape[1]}")

    logger.info("Transform script completed successfully")
    return cleaned_df


if __name__ == "__main__":
    main()
