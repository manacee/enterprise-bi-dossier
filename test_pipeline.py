from pipeline import generate_and_load_data, run_analytical_queries

def test_data_generation_and_no_nulls(tmp_path):
    db_file = str(tmp_path / "test_bi.db")
    df = generate_and_load_data(db_file)
    assert len(df) > 0, "Transactions table must not be empty"
    assert df["revenue"].isnull().sum() == 0, "Revenue contains null values"
    assert (df["revenue"] >= 0).all(), "Negative revenue detected"

def test_sql_window_and_churn_bounds(tmp_path):
    db_file = str(tmp_path / "test_bi.db")
    generate_and_load_data(db_file)
    summary = run_analytical_queries(db_file)
    assert not summary.empty, "SQL analytical output should not be empty"
    assert summary["churn_rate_pct"].between(0, 100).all(), "Churn rate out of [0, 100] bounds"
    assert "rolling_3m_avg_mrr" in summary.columns
