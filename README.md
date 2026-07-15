# 🚀 Loan Approval Assistant – End-to-End Data Engineering ETL Pipeline

## 📌 Project Overview

The Loan Approval Assistant is an end-to-end Data Engineering project that demonstrates how raw loan application data is extracted, transformed, validated, and loaded into PostgreSQL for business analytics.

The project simulates a real-world ETL pipeline by processing **10,000 loan applications**, performing data quality checks, and generating analytical SQL reports.

---

# 🏗️ Architecture

![Loan Approval ETL Architecture](docs/architecture.png)


```text
                    Loan Dataset (CSV)
                            │
                            ▼
                Extract Layer (Python)
                            │
                            ▼
              Transform Layer (Pandas)
                            │
                            ▼
                Data Validation Layer
                            │
                            ▼
              Load Layer (PostgreSQL)
                            │
                            ▼
                  SQL Analytics Layer
                            │
                            ▼
                   Business Reports
```

---

# ✨ Features

- Extract loan application data from CSV
- Transform data using Pandas
- Remove duplicate records
- Validate missing values
- Validate annual income and loan amount
- Apply business rules for loan approval
- Load cleaned data into PostgreSQL
- Generate business insights using SQL
- Generate synthetic dataset (10,000 records)
- Docker support for PostgreSQL
- Logging throughout the ETL pipeline

---

# 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python 3 |
| Data Processing | Pandas |
| Database | PostgreSQL |
| Database Driver | psycopg2 |
| Containerization | Docker |
| Version Control | Git & GitHub |
| Cloud | AWS S3 (Planned) |
| IDE | Cursor / VS Code |

---

# 📂 Project Structure

```text
Loan-Approval-Assistant
│
├── config/
├── data/
├── database/
├── docker/
├── docs/
├── reports/
│   └── data_quality_report.md
│
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── run_pipeline.py
│   └── generate_data.py
│
├── sql/
│   └── analytics.sql
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

# 🔄 ETL Workflow

## Step 1 – Extract

- Read raw loan application data from CSV
- Validate source file
- Load data into a Pandas DataFrame

---

## Step 2 – Transform

- Convert column names to lowercase
- Remove duplicate records
- Trim whitespace
- Validate annual income
- Validate loan amount
- Apply business validation rules

---

## Step 3 – Load

- Connect to PostgreSQL
- Insert cleaned records
- Prevent duplicate inserts using PostgreSQL constraints

---

# 📊 SQL Analytics

The project provides SQL queries for business analysis, including:

- Total Loan Applications
- Loan Approval Summary
- Average Annual Income
- Average Loan Amount
- Highest Loan Amount
- Lowest Loan Amount
- Average Credit Score
- Applications by Property Area
- Applications by Education
- Self-employed vs Salaried Applicants

---

# 📈 Dataset

The project generates a synthetic dataset containing **10,000 loan applications** with:

- Applicant Information
- Annual Income
- Co-applicant Income
- Loan Amount
- Loan Term
- Credit Score
- Credit History
- Property Area
- Loan Purpose
- Loan Status

---

# ▶️ Getting Started

## 1. Clone Repository

```bash
git clone https://github.com/Komal645/loan-approval-assistant.git
cd loan-approval-assistant
```

---

## 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3. Start PostgreSQL

```bash
docker-compose up -d
```

---

## 4. Generate Dataset

```bash
python scripts/generate_data.py
```

---

## 5. Run ETL Pipeline

```bash
python scripts/run_pipeline.py
```

---

# 📊 Sample Pipeline Output

```text
========== ETL PIPELINE STARTED ==========

Successfully loaded 10000 rows

Transformation Complete

Connected to PostgreSQL

10000 Records Inserted Successfully

========== ETL PIPELINE COMPLETED ==========
```

---

# 📋 Data Quality Checks

The ETL pipeline validates:

- Duplicate Records
- Missing Values
- Annual Income > 0
- Loan Amount > 0
- Credit Score Validation
- Loan Approval Business Rules

---

# 📌 Business Rules

A loan is **Approved** when:

- Credit Score ≥ 700
- Annual Income ≥ 50,000

Otherwise, the loan is marked as **Rejected**.

---

# 🚀 Future Enhancements

- AWS S3 Integration
- Apache Airflow Scheduling
- Incremental Data Loading
- Dashboard Integration (Power BI / Tableau)
- CI/CD Pipeline

---

# 👨‍💻 Author

**Komal**

GitHub: **https://github.com/Komal645**

---

# ⭐ Key Skills Demonstrated

- Python Programming
- ETL Pipeline Development
- Data Cleaning & Validation
- PostgreSQL
- SQL Analytics
- Docker
- Git & GitHub
- Synthetic Data Generation
- Data Engineering Best Practices