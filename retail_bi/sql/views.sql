-- Run after loading sales_clean and customer_rfm tables into SQLite.
DROP VIEW IF EXISTS vw_monthly_sales;
CREATE VIEW vw_monthly_sales AS
SELECT year_month, ROUND(SUM(line_revenue_gbp),2) revenue_gbp,
 COUNT(DISTINCT InvoiceNo) orders, COUNT(DISTINCT CustomerID) customers,
 SUM(Quantity) units
FROM sales_clean GROUP BY year_month;

DROP VIEW IF EXISTS vw_country_performance;
CREATE VIEW vw_country_performance AS
SELECT Country, ROUND(SUM(line_revenue_gbp),2) revenue_gbp,
 COUNT(DISTINCT InvoiceNo) orders, COUNT(DISTINCT CustomerID) customers,
 ROUND(SUM(line_revenue_gbp)/NULLIF(COUNT(DISTINCT InvoiceNo),0),2) average_order_value_gbp
FROM sales_clean GROUP BY Country;

DROP VIEW IF EXISTS vw_product_performance;
CREATE VIEW vw_product_performance AS
SELECT StockCode, Description, ROUND(SUM(line_revenue_gbp),2) revenue_gbp,
 SUM(Quantity) units, COUNT(DISTINCT InvoiceNo) orders
FROM sales_clean GROUP BY StockCode, Description;

DROP VIEW IF EXISTS vw_customer_value;
CREATE VIEW vw_customer_value AS
SELECT CustomerID, frequency, monetary, recency_days, RFM_score, segment
FROM customer_rfm;

DROP VIEW IF EXISTS vw_monthly_sales_mom;
CREATE VIEW vw_monthly_sales_mom AS
WITH m AS (SELECT year_month,revenue_gbp,
 LAG(revenue_gbp) OVER (ORDER BY year_month) previous_month_revenue
 FROM vw_monthly_sales)
SELECT year_month,revenue_gbp,previous_month_revenue,
 ROUND(100.0*(revenue_gbp-previous_month_revenue)/NULLIF(previous_month_revenue,0),2) mom_growth_pct
FROM m;
