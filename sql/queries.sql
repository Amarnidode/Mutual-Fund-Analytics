-- 1 Top 5 Funds by AUM

SELECT *
FROM fact_aum
ORDER BY aum DESC
LIMIT 5;

-- 2 Average NAV by Month

SELECT
strftime('%Y-%m',full_date),
AVG(nav)
FROM fact_nav n
JOIN dim_date d
ON n.date_id=d.date_id
GROUP BY 1;

-- 3 SIP YoY Growth

SELECT year,
SUM(amount)
FROM fact_transactions
WHERE transaction_type='SIP'
GROUP BY year;

-- 4 Transactions by State

SELECT state,
COUNT(*)
FROM fact_transactions
GROUP BY state;

-- 5 Expense Ratio <1%

SELECT *
FROM fact_performance
WHERE expense_ratio <1;

-- 6 Highest Return Funds

SELECT *
FROM fact_performance
ORDER BY return_5y DESC;

-- 7 Average AUM by Fund House

SELECT fund_house,
AVG(aum)
FROM fact_aum a
JOIN dim_fund f
ON a.fund_id=f.fund_id
GROUP BY fund_house;

-- 8 Most Active States

SELECT state,
SUM(amount)
FROM fact_transactions
GROUP BY state;

-- 9 Monthly Redemption

SELECT month,
SUM(amount)
FROM fact_transactions
WHERE transaction_type='REDEMPTION'
GROUP BY month;

-- 10 Best Sharpe Ratio

SELECT *
FROM fact_performance
ORDER BY sharpe_ratio DESC;
