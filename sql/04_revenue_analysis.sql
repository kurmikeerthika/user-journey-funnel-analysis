-- ============================================================
-- Query 9: Overall Revenue Metrics
-- Why: Executive-level summary numbers for the dashboard's
-- "Executive Overview" page
-- ============================================================
SELECT
    COUNT(*) AS total_orders,
    ROUND(SUM(purchase_amount), 2) AS total_revenue,
    ROUND(AVG(purchase_amount), 2) AS avg_order_value,
    ROUND(MIN(purchase_amount), 2) AS min_order_value,
    ROUND(MAX(purchase_amount), 2) AS max_order_value
FROM funnel_events
WHERE funnel_stage = 'Purchase';


-- ============================================================
-- Query 10: Revenue by City and Traffic Source
-- Why: Verifies that purchase amounts vary by city/traffic source
-- (as designed in Step 2) - identifies highest-value segments
-- ============================================================
SELECT
    location,
    traffic_source,
    COUNT(*) AS num_orders,
    ROUND(SUM(purchase_amount), 2) AS total_revenue,
    ROUND(AVG(purchase_amount), 2) AS avg_order_value
FROM funnel_events
WHERE funnel_stage = 'Purchase'
GROUP BY location, traffic_source
ORDER BY avg_order_value DESC
LIMIT 10;



-- ============================================================
-- Query 11: Revenue Contribution by Device Type
-- Why: Even if Mobile converts less, does it still contribute
-- significant revenue due to higher volume? Important for
-- prioritization decisions.
-- ============================================================
SELECT
    device_type,
    COUNT(*) AS num_orders,
    ROUND(SUM(purchase_amount), 2) AS total_revenue,
    ROUND(AVG(purchase_amount), 2) AS avg_order_value,
    ROUND(100.0 * SUM(purchase_amount) / (
        SELECT SUM(purchase_amount) FROM funnel_events WHERE funnel_stage = 'Purchase'
    ), 2) AS pct_of_total_revenue
FROM funnel_events
WHERE funnel_stage = 'Purchase'
GROUP BY device_type
ORDER BY total_revenue DESC;