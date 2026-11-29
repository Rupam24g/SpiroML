from pathlib import Path
import sqlite3
import zipfile
import urllib.request
import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu

ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/"retail_bi"/"data"/"raw"
OUT=ROOT/"retail_bi"/"data"/"processed"
RAW.mkdir(parents=True,exist_ok=True); OUT.mkdir(parents=True,exist_ok=True)

def load_data():
    path=RAW/"online_retail.xlsx"
    if not path.exists():
        url="https://archive.ics.uci.edu/static/public/352/online+retail.zip"
        zpath=RAW/"online_retail.zip"
        urllib.request.urlretrieve(url,zpath)
        with zipfile.ZipFile(zpath) as z:
            xlsx=next(n for n in z.namelist() if n.lower().endswith(".xlsx"))
            z.extract(xlsx,RAW)
            path=RAW/xlsx
    df=pd.read_excel(path,engine="openpyxl")
    df.columns=[str(c).strip().replace(" ","") for c in df.columns]
    required=["InvoiceNo","StockCode","Description","Quantity","InvoiceDate","UnitPrice","CustomerID","Country"]
    missing=set(required)-set(df.columns)
    if missing: raise ValueError(f"Missing columns: {sorted(missing)}")
    return df[required].copy()

def main():
    raw=load_data()
    d=raw.copy()
    d["InvoiceNo"]=d["InvoiceNo"].astype(str).str.strip()
    d["InvoiceDate"]=pd.to_datetime(d["InvoiceDate"],errors="coerce",dayfirst=True)
    for c in ["Quantity","UnitPrice","CustomerID"]: d[c]=pd.to_numeric(d[c],errors="coerce")
    d["is_cancellation_invoice"]=d["InvoiceNo"].str.upper().str.startswith("C")
    d["is_return_or_cancel"]=d["is_cancellation_invoice"]|(d["Quantity"]<0)
    d["line_revenue_gbp"]=d["Quantity"]*d["UnitPrice"]
    d["year_month"]=d["InvoiceDate"].dt.to_period("M").astype("string")
    d["is_valid_positive_sale"]=(d["InvoiceDate"].notna() & ~d["is_cancellation_invoice"] &
                                  (d["Quantity"]>0)&(d["UnitPrice"]>0)&d["StockCode"].notna())
    sales=d.loc[d["is_valid_positive_sale"]].copy()
    if sales.empty: raise ValueError("No valid positive sales rows after cleaning.")
    cust=sales.dropna(subset=["CustomerID"]).copy()
    snap=cust["InvoiceDate"].max()+pd.Timedelta(days=1)
    rfm=cust.groupby("CustomerID").agg(last_purchase=("InvoiceDate","max"),
        frequency=("InvoiceNo","nunique"),monetary=("line_revenue_gbp","sum")).reset_index()
    rfm["recency_days"]=(snap-rfm["last_purchase"]).dt.days
    for col,labels in [("recency_days",[4,3,2,1]),("frequency",[1,2,3,4]),("monetary",[1,2,3,4])]:
        rfm[{"recency_days":"R_score","frequency":"F_score","monetary":"M_score"}[col]]=pd.qcut(
            rfm[col].rank(method="first"),4,labels=labels).astype(int)
    rfm["RFM_score"]=rfm[["R_score","F_score","M_score"]].astype(str).agg("".join,axis=1)
    rfm["segment"]=np.select([
        (rfm.R_score>=3)&(rfm.F_score>=3)&(rfm.M_score>=3),
        (rfm.R_score>=3)&(rfm.F_score<=2),
        (rfm.R_score<=2)&(rfm.F_score>=3),
        (rfm.R_score<=2)&(rfm.F_score<=2)],
        ["Champions","New/Promising","At Risk – Previously Frequent","Hibernating"],default="Regular")
    monthly=sales.groupby("year_month").agg(revenue_gbp=("line_revenue_gbp","sum"),
        orders=("InvoiceNo","nunique"),customers=("CustomerID","nunique"),units=("Quantity","sum")).reset_index()
    inv=sales.groupby(["InvoiceNo","Country"],as_index=False).agg(order_value_gbp=("line_revenue_gbp","sum"))
    uk=inv.loc[inv.Country.eq("United Kingdom"),"order_value_gbp"]
    other=inv.loc[~inv.Country.eq("United Kingdom"),"order_value_gbp"]
    test=mannwhitneyu(uk,other,alternative="two-sided") if len(uk) and len(other) else None
    quality=pd.DataFrame([{
        "raw_rows":len(raw),"positive_sales_rows":len(sales),
        "cancellation_invoice_rows":int(d.is_cancellation_invoice.sum()),
        "negative_quantity_rows":int((d.Quantity<0).sum()),
        "missing_customer_id_rows":int(d.CustomerID.isna().sum()),
        "duplicate_source_rows":int(raw.duplicated().sum()),
        "date_min":str(sales.InvoiceDate.min()),"date_max":str(sales.InvoiceDate.max())}])
    monthly.to_csv(OUT/"monthly_kpis.csv",index=False)
    rfm.to_csv(OUT/"customer_rfm.csv",index=False)
    quality.to_csv(OUT/"data_quality.csv",index=False)
    if test:
        pd.DataFrame([{"test":"Mann-Whitney U, two-sided","n_UK":len(uk),"n_non_UK":len(other),
          "median_UK_GBP":uk.median(),"median_non_UK_GBP":other.median(),
          "U_statistic":test.statistic,"p_value":test.pvalue}]).to_csv(OUT/"uk_vs_nonuk_test.csv",index=False)
    db=ROOT/"retail_bi"/"data"/"retail_analytics.sqlite"
    with sqlite3.connect(db) as con:
        sales.to_sql("sales_clean",con,if_exists="replace",index=False)
        d.to_sql("transactions_all",con,if_exists="replace",index=False)
        rfm.to_sql("customer_rfm",con,if_exists="replace",index=False)
        con.executescript((ROOT/"retail_bi"/"sql"/"views.sql").read_text(encoding="utf-8"))
    print("Pipeline completed. Outputs saved to",OUT)
    print(quality.to_string(index=False))
    print("Retail sales are revenue, not profit. Read README for limitations.")

if __name__=="__main__": main()
