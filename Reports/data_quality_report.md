# Data Quality Report

## Dataset Information

- Source: loan_data_large.csv
- Total Records: 10,000
- Columns: 18

---

## Data Validation Performed

### Duplicate Records

- Checked for duplicate loan applications
- Duplicate records removed before loading

### Missing Values

- Checked every column for NULL values

### Financial Validation

- Annual Income must be greater than 0
- Loan Amount must be greater than 0

### Credit Score Validation

- Credit Score generated between 550–850

### Loan Status Logic

Approved if:

- Credit Score ≥ 700
- Annual Income ≥ 50,000

Otherwise:

- Rejected

---

## Final Result

✔ Dataset Passed Validation

Ready for PostgreSQL Loading