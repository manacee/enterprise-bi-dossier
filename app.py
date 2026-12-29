import os
import plotly.express as px
import streamlit as st
from pipeline import generate_and_load_data, run_analytical_queries

st.set_page_config(page_title="Enterprise BI & Revenue Retention Dossier", layout="wide")
st.title("Enterprise BI & Revenue Retention Analytics Dashboard")

if not os.path.exists("enterprise_bi.db"):
    generate_and_load_data()

df = run_analytical_queries()

segments = st.sidebar.multiselect("Customer Segment", df["segment"].unique(), default=list(df["segment"].unique()))
regions = st.sidebar.multiselect("Region", df["region"].unique(), default=list(df["region"].unique()))
filtered = df[df["segment"].isin(segments) & df["region"].isin(regions)]

col1, col2, col3 = st.columns(3)
col1.metric("Total Cumulative Revenue ($)", f"${filtered['total_mrr'].sum():,.2f}")
col2.metric("Avg Monthly Churn Rate (%)", f"{filtered['churn_rate_pct'].mean():.2f}%")
col3.metric("Total Churned Accounts", int(filtered["churned_accounts"].sum()))

c1, c2 = st.columns(2)
with c1:
    mrr_trend = filtered.groupby(["billing_month", "segment"], as_index=False)["total_mrr"].sum()
    fig_mrr = px.line(mrr_trend, x="billing_month", y="total_mrr", color="segment", markers=True,
                      title="Monthly Recurring Revenue (MRR) Trend by Segment")
    st.plotly_chart(fig_mrr, use_container_width=True)

with c2:
    churn_seg = filtered.groupby("segment", as_index=False)["churn_rate_pct"].mean()
    fig_churn = px.bar(churn_seg, x="segment", y="churn_rate_pct", color="segment",
                       title="Average Monthly Churn Rate (%) by Segment")
    st.plotly_chart(fig_churn, use_container_width=True)

st.subheader("SQL Analytical Warehouse Output (CTEs + Window Functions)")
st.dataframe(filtered, use_container_width=True)
