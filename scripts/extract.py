"""
Extract and inspect raw loan application data from CSV.

This script is the first step in the ETL pipeline: it loads the source file
and performs an initial data quality check before transformation or loading.
"""

import logging
from pathlib import Path

import pandas as pd

# Configure logging so pipeline steps are visible in the console and log files.
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

# Resolve paths relative to the project root so the script works from any cwd.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = Path(__file__).parent.parent / "data" / "loan_data_large.csv"


def extract_loan_data(file_path: Path) -> pd.DataFrame:
    """
    Read loan application records from a CSV file into a pandas DataFrame.

    Args:
        file_path: Absolute or relative path to the CSV source file.

    Returns:
        DataFrame containing all loan application records.
    """
    logger.info("Starting data extraction from: %s", file_path)

    # Read CSV into memory; pandas infers column types from the file contents.
    df = pd.read_csv(file_path)

    logger.info("Successfully loaded %d rows and %d columns", *df.shape)
    return df


def inspect_dataset(df: pd.DataFrame) -> None:
    """
    Print a summary of the dataset for exploratory review.

    Shows a sample of records, overall dimensions, column names,
    and any missing values per column.
    """
    logger.info("Inspecting dataset contents and quality")

    # Preview the first few rows to verify structure and sample values.
    print("\n--- First 5 Rows ---")
    print(df.head())

    # Shape returns (number of rows, number of columns).
    print("\n--- Dataset Shape ---")
    print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

    # List every column name to confirm the schema matches expectations.
    print("\n--- Column Names ---")
    print(df.columns.tolist())

    # Count null/missing values per column; 0 means the column is complete.
    print("\n--- Missing Values ---")
    print(df.isnull().sum())


def main() -> None:
    """Run the extract-and-inspect pipeline."""
    logger.info("Extract script started")

    # Fail early with a clear message if the source file is missing.
    if not DATA_FILE.exists():
        logger.error("Data file not found: %s", DATA_FILE)
        raise FileNotFoundError(f"Expected data file at {DATA_FILE}")

    # Load data, then print inspection summary to stdout.
    loan_df = extract_loan_data(DATA_FILE)
    inspect_dataset(loan_df)

    logger.info("Extract script completed successfully")


if __name__ == "__main__":
    main()
