# SpiroML — Spirometry Analytics

A focused repository for spirometry data processing, respiratory parameter analysis, mathematical modelling and exploratory visualisation.

## Scope
- Spirometry data cleaning and validation
- FEV1, FVC and FEV1/FVC analysis
- Respiratory mechanics modelling and parameter estimation
- Exploratory visualisations and dashboard development
- Research-oriented analysis using authorised, de-identified data

## Run the dashboard locally
```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Upload an authorised, de-identified CSV containing FEV1, FVC and/or FEV1/FVC columns. Dashboard statistics are calculated from the uploaded file at runtime.

## Clinical note
This is a research/educational analytics prototype, not a medical device or diagnostic system. It does not replace interpretation by qualified healthcare professionals.
