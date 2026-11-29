# Retail BI setup and interpretation

1. Obtain the UCI Online Retail workbook from https://archive.ics.uci.edu/dataset/352/online-retail.
2. Run the parent retail pipeline to create `sales_clean`, `customer_rfm`, `transactions_all` and `dim_date`.
3. Execute `sql/views.sql` in SQLite.
4. Import generated CSVs into Power BI Desktop and add `measures.dax`.
5. Reconcile totals against the pipeline outputs before publishing screenshots.

## Definitions and cautions
- Revenue = positive quantity × unit price, GBP; it is not profit.
- Cancelled/return rows are flagged and excluded from positive-sales KPIs.
- Missing CustomerID rows may remain in transaction totals but are excluded from RFM.
- RFM is based on recency, frequency and monetary value in the historical observation window.
- Recommendations are hypotheses for further testing; the dataset has no campaign exposure or outcome data to estimate retention uplift.
