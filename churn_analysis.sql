
-- Customer Churn Analysis SQL Queries

-- 1. Total customers
SELECT COUNT(*) AS total_customers FROM customers;

-- 2. Churn rate
SELECT 
SUM(churn) AS churned_customers,
COUNT(*) AS total_customers,
ROUND(SUM(churn)*100.0/COUNT(*),2) AS churn_rate_percentage
FROM customers;

-- 3. Average monthly spend by churn status
SELECT churn, AVG(monthly_spend) AS avg_spend
FROM customers
GROUP BY churn;

-- 4. Churn by contract type
SELECT contract_type,
COUNT(*) AS customers,
SUM(churn) AS churned
FROM customers
GROUP BY contract_type;

-- 5. High risk customers (low activity + short tenure)
SELECT *
FROM customers
WHERE tenure_months < 6
AND days_since_last_activity > 30;
