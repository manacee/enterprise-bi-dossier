# enterprise-bi-dossier
# Enterprise BI & Revenue Retention Analytics Dossier

End-to-end Python & SQL data pipeline, `pytest` unit test suite, and interactive Streamlit BI dashboard analyzing SaaS Monthly Recurring Revenue (MRR), rolling 3-month averages, and segment churn.

- **Live Interactive BI Dashboard:** https://streamlit.app
- **Technical Findings Report (PDF):** [Enterprise_BI_Technical_Report.pdf](./Enterprise_BI_Technical_Report.pdf)

## Key Metrics
- **Total Cumulative Revenue:** $2,055,220.06
- **Average Monthly Churn Rate:** 4.61%
- **Total Churned Accounts:** 209

## Run Locally
```bash
pip install -r requirements.txt
python pipeline.py
pytest
streamlit run app.py
