"""
Generate a realistic loan application dataset.
"""

import csv
import random
from pathlib import Path

OUTPUT_FILE = Path(__file__).parent.parent / "data" / "loan_data_large.csv"
NUMBER_OF_RECORDS = 10000

FIRST_NAMES = [
    "John", "Emma", "Michael", "Sophia", "David",
    "Olivia", "James", "Ava", "Daniel", "Mia"
]

LAST_NAMES = [
    "Smith", "Johnson", "Brown", "Wilson", "Taylor",
    "Thomas", "Lee", "Martin", "Clark", "Walker"
]

PROPERTY_AREAS = ["Urban", "Semiurban", "Rural"]

LOAN_PURPOSES = [
    "Home",
    "Education",
    "Business",
    "Car",
    "Personal"
]

EDUCATION = ["Graduate", "Not Graduate"]

SELF_EMPLOYED = ["Yes", "No"]

MARITAL_STATUS = ["Married", "Single"]

GENDER = ["Male", "Female"]

HEADERS = [
    "application_id",
    "applicant_name",
    "age",
    "gender",
    "marital_status",
    "dependents",
    "education",
    "self_employed",
    "employment_years",
    "annual_income",
    "coapplicant_income",
    "loan_amount",
    "loan_term_months",
    "credit_score",
    "credit_history",
    "property_area",
    "loan_purpose",
    "loan_status",
]


def generate_record(application_number):
    """Generate one realistic loan application."""

    annual_income = random.randint(30000, 150000)
    loan_amount = random.randint(5000, 50000)
    credit_score = random.randint(550, 850)

    if credit_score >= 700 and annual_income >= 50000:
        loan_status = "Approved"
    else:
        loan_status = "Rejected"

    return [
        f"APP-{application_number:05d}",
        f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}",
        random.randint(21, 60),
        random.choice(GENDER),
        random.choice(MARITAL_STATUS),
        random.randint(0, 4),
        random.choice(EDUCATION),
        random.choice(SELF_EMPLOYED),
        random.randint(1, 35),
        annual_income,
        random.randint(0, 50000),
        loan_amount,
        random.choice([60, 120, 180, 240, 360]),
        credit_score,
        random.choice([0, 1]),
        random.choice(PROPERTY_AREAS),
        random.choice(LOAN_PURPOSES),
        loan_status,
    ]


def generate_dataset():
    """Generate the complete CSV dataset."""

    print(f"Generating {NUMBER_OF_RECORDS} loan applications...")

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(HEADERS)

        for i in range(1, NUMBER_OF_RECORDS + 1):
            writer.writerow(generate_record(i))

    print(f"Dataset created successfully!")
    print(f"Location: {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_dataset()