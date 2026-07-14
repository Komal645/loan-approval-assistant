-- ==========================================
-- Loan Approval Analytics
-- ==========================================

-- 1. Total Loan Applications
SELECT COUNT(*) AS total_applications
FROM loan_applications;


-- 2. Loan Approval Summary
SELECT
    loan_status,
    COUNT(*) AS total
FROM loan_applications
GROUP BY loan_status;


-- 3. Average Annual Income
SELECT
    ROUND(AVG(annual_income),2) AS average_income
FROM loan_applications;


-- 4. Average Loan Amount
SELECT
    ROUND(AVG(loan_amount),2) AS average_loan_amount
FROM loan_applications;


-- 5. Highest Loan Amount
SELECT
    MAX(loan_amount) AS highest_loan
FROM loan_applications;


-- 6. Lowest Loan Amount
SELECT
    MIN(loan_amount) AS lowest_loan
FROM loan_applications;


-- 7. Average Credit Score
SELECT
    ROUND(AVG(credit_score),2) AS average_credit_score
FROM loan_applications;


-- 8. Applications by Property Area
SELECT
    property_area,
    COUNT(*) AS applications
FROM loan_applications
GROUP BY property_area
ORDER BY applications DESC;


-- 9. Applications by Education
SELECT
    education,
    COUNT(*) AS total
FROM loan_applications
GROUP BY education;


-- 10. Self Employed vs Salaried
SELECT
    self_employed,
    COUNT(*) AS total
FROM loan_applications
GROUP BY self_employed;