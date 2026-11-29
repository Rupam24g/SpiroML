# Retail Business Intelligence & Sales Analytics

Portfolio analysis using the public UCI Online Retail dataset (historical 2010–2011).
Source: https://archive.ics.uci.edu/dataset/352/online-retail — DOI https://doi.org/10.24432/C5BW33.

## Contents
- `sql/views.sql`: SQLite monthly, country, product, customer and month-over-month reporting views.
- `power_bi/measures.dax`: Power BI KPI measures.
- `README.md`: data provenance, questions, limitations and setup notes.

## Business questions
1. How do monthly sales and order values change?
2. Which countries/products contribute most to sales?
3. How concentrated is customer revenue?
4. Which RFM segments may merit retention or re-engagement?

Revenue is sales value, not profit. The public dataset contains no cost, inventory, campaign or customer-contact data; therefore ROI and causal retention impact cannot be established.

## Dashboard publication status
SQL and DAX assets are published here. A PBIX/Tableau Public workbook and hosted dashboard are not yet published. Do not describe them as live until uploaded and validated.
