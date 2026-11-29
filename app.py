import re
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="SpiroML | Pulmonary Function Analytics", page_icon="🫁", layout="wide")
st.title("SpiroML | Pulmonary Function Analytics")
st.caption("Exploratory spirometry dashboard — not a diagnostic tool.")
st.info("Upload an authorised, de-identified CSV. All metrics are calculated from your file at runtime.")

ALIASES = {
    "FEV1": ["fev1", "fev1_l", "fev1 (l)"],
    "FVC": ["fvc", "fvc_l", "fvc (l)"],
    "FEV1_FVC": ["fev1_fvc", "fev1/fvc", "fev1_fvc_ratio"],
    "Age": ["age", "age_years"],
    "Sex": ["sex", "gender"],
    "Pattern": ["pattern", "diagnosis", "class", "label", "fev1_fvc_label"],
}
def norm(s): return re.sub(r"[^a-z0-9]+", "", str(s).lower())
upload = st.file_uploader("Upload spirometry CSV", type=["csv"])
if upload is None:
    st.write("Supported fields: FEV1, FVC, FEV1/FVC; optional Age, Sex and pre-existing Pattern labels.")
    st.stop()
raw = pd.read_csv(upload)
if raw.empty:
    st.warning("The uploaded file is empty.")
    st.stop()
cols = {norm(c): c for c in raw.columns}
mapping = {}
for target, aliases in ALIASES.items():
    for alias in aliases:
        if norm(alias) in cols:
            mapping[target] = cols[norm(alias)]
            break
if not any(k in mapping for k in ["FEV1", "FVC", "FEV1_FVC"]):
    st.error("No recognised spirometry columns. Include FEV1, FVC or FEV1/FVC.")
    st.stop()
data = pd.DataFrame(index=raw.index)
for target, source in mapping.items():
    data[target] = raw[source]
for col in ["FEV1", "FVC", "FEV1_FVC", "Age"]:
    if col in data: data[col] = pd.to_numeric(data[col], errors="coerce")
if "FEV1_FVC" not in data and {"FEV1", "FVC"}.issubset(data.columns):
    data["FEV1_FVC"] = data["FEV1"] / data["FVC"].replace(0, np.nan)
elif "FEV1_FVC" in data:
    q = data["FEV1_FVC"].dropna()
    if not q.empty and q.median() > 1.5: data["FEV1_FVC"] /= 100
for optional in ["Sex", "Pattern"]:
    if optional in mapping: data[optional] = raw[mapping[optional]].astype("string")

st.subheader("Dataset overview")
c = st.columns(4)
c[0].metric("Uploaded rows", f"{len(raw):,}")
c[1].metric("Recognised fields", len(mapping))
measure_cols = [x for x in ["FEV1","FVC","FEV1_FVC"] if x in data]
c[2].metric("Rows with measurements", f"{data[measure_cols].notna().any(axis=1).sum():,}")
c[3].metric("Duplicate rows", f"{raw.duplicated().sum():,}")

st.subheader("Data quality")
quality=[]
for col in measure_cols + (["Age"] if "Age" in data else []):
    quality.append({"Field":col,"Missing":int(data[col].isna().sum()),"Missing %":round(100*data[col].isna().mean(),2)})
st.dataframe(pd.DataFrame(quality), use_container_width=True, hide_index=True)
flags=[]
if "FEV1" in data: flags.append(data["FEV1"].notna() & (data["FEV1"] <= 0))
if "FVC" in data: flags.append(data["FVC"].notna() & (data["FVC"] <= 0))
if {"FEV1","FVC"}.issubset(data.columns):
    flags.append(data["FEV1"].notna() & data["FVC"].notna() & (data["FEV1"] > data["FVC"]))
if flags:
    flagged=pd.concat(flags,axis=1).any(axis=1)
    st.write(f"Basic review flags: **{int(flagged.sum()):,}** rows. These are data checks, not clinical quality grades.")

st.subheader("Measurement distributions")
tabs=st.tabs(measure_cols)
for tab,col in zip(tabs,measure_cols):
    with tab:
        st.plotly_chart(px.histogram(data,x=col,nbins=35,marginal="box",title=f"{col} distribution"),use_container_width=True)
        vals=data[col].dropna()
        m=st.columns(3)
        m[0].metric("Mean",f"{vals.mean():.3f}" if len(vals) else "N/A")
        m[1].metric("Median",f"{vals.median():.3f}" if len(vals) else "N/A")
        m[2].metric("Std. dev.",f"{vals.std():.3f}" if len(vals)>1 else "N/A")
if "Pattern" in data and data["Pattern"].notna().any():
    counts=data["Pattern"].fillna("Missing").value_counts().rename_axis("Pattern").reset_index(name="Rows")
    st.subheader("Existing labels in uploaded data")
    st.plotly_chart(px.bar(counts,x="Pattern",y="Rows"),use_container_width=True)
    st.caption("Labels are displayed as supplied; this dashboard does not independently diagnose or validate them.")
if "Age" in data:
    st.subheader("Measurement by age")
    chosen=st.selectbox("Measurement",measure_cols)
    plot=data.dropna(subset=["Age",chosen])
    if not plot.empty:
        st.plotly_chart(px.scatter(plot,x="Age",y=chosen,color="Sex" if "Sex" in plot else None,opacity=.55),use_container_width=True)
summary=data.describe(include="all").transpose().reset_index(names="Field")
st.download_button("Download summary CSV",summary.to_csv(index=False).encode(), "spirometry_summary.csv","text/csv")
st.download_button("Download mapped data CSV",data.to_csv(index=False).encode(),"spirometry_mapped.csv","text/csv")
st.caption("Research/education prototype only. Clinical interpretation requires qualified professionals and full patient context.")
