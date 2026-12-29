WITH monthly_segment_metrics AS (
    SELECT
        t.billing_month,
        c.segment,
        c.region,
        COUNT(DISTINCT t.customer_id) AS total_accounts,
        SUM(CASE WHEN t.status = 'Active' THEN 1 ELSE 0 END) AS active_accounts,
        SUM(CASE WHEN t.status = 'Churned' THEN 1 ELSE 0 END) AS churned_accounts,
        ROUND(SUM(t.revenue), 2) AS total_mrr
    FROM transactions t
    INNER JOIN customers c ON t.customer_id = c.customer_id
    GROUP BY t.billing_month, c.segment, c.region
)
SELECT
    billing_month,
    segment,
    region,
    total_accounts,
    active_accounts,
    churned_accounts,
    ROUND(100.0 * churned_accounts / NULLIF(total_accounts, 0), 2) AS churn_rate_pct,
    total_mrr,
    ROUND(
        AVG(total_mrr) OVER (
            PARTITION BY segment, region
            ORDER BY billing_month
            ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
        ), 2
    ) AS rolling_3m_avg_mrr
FROM monthly_segment_metrics
ORDER BY billing_month, segment, region;
