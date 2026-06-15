-- ============================================================
-- Query 5: Conversion Rate by Device Type
-- Why: Tests our hypothesis that Mobile has lower conversion
-- due to higher drop-off at Signup & Checkout
-- ============================================================
WITH visitors AS (
    SELECT device_type, COUNT(DISTINCT user_id) AS total_visitors
    FROM funnel_events
    WHERE funnel_stage = 'Visit'
    GROUP BY device_type
),
purchasers AS (
    SELECT device_type, COUNT(DISTINCT user_id) AS total_purchasers
    FROM funnel_events
    WHERE funnel_stage = 'Purchase'
    GROUP BY device_type
)
SELECT
    v.device_type,
    v.total_visitors,
    COALESCE(p.total_purchasers, 0) AS total_purchasers,
    ROUND(100.0 * COALESCE(p.total_purchasers, 0) / v.total_visitors, 2) AS conversion_rate_pct
FROM visitors v
LEFT JOIN purchasers p ON v.device_type = p.device_type
ORDER BY conversion_rate_pct DESC;


-- ============================================================
-- Query 6: Conversion Rate by Traffic Source
-- Why: Tests hypothesis - Organic Search highest, Paid Ads lower,
-- Email highest RETENTION (we'll check retention separately too)
-- ============================================================
WITH visitors AS (
    SELECT traffic_source, COUNT(DISTINCT user_id) AS total_visitors
    FROM funnel_events
    WHERE funnel_stage = 'Visit'
    GROUP BY traffic_source
),
purchasers AS (
    SELECT traffic_source, COUNT(DISTINCT user_id) AS total_purchasers
    FROM funnel_events
    WHERE funnel_stage = 'Purchase'
    GROUP BY traffic_source
)
SELECT
    v.traffic_source,
    v.total_visitors,
    COALESCE(p.total_purchasers, 0) AS total_purchasers,
    ROUND(100.0 * COALESCE(p.total_purchasers, 0) / v.total_visitors, 2) AS conversion_rate_pct
FROM visitors v
LEFT JOIN purchasers p ON v.traffic_source = p.traffic_source
ORDER BY conversion_rate_pct DESC;



-- ============================================================
-- Query 7: Funnel Stage Counts by Traffic Source
-- Why: To verify Email has the highest RETENTION through each stage
-- (retention = % of that source's visitors who reach EACH stage,
-- not just the final purchase)
-- ============================================================
WITH stage_counts AS (
    SELECT
        traffic_source,
        funnel_stage,
        COUNT(DISTINCT user_id) AS users_reached,
        CASE funnel_stage
            WHEN 'Visit' THEN 1
            WHEN 'Signup' THEN 2
            WHEN 'Add to Cart' THEN 3
            WHEN 'Checkout' THEN 4
            WHEN 'Purchase' THEN 5
        END AS stage_order
    FROM funnel_events
    GROUP BY traffic_source, funnel_stage
),
visit_base AS (
    SELECT traffic_source, users_reached AS visit_count
    FROM stage_counts
    WHERE funnel_stage = 'Visit'
)
SELECT
    sc.traffic_source,
    sc.funnel_stage,
    sc.users_reached,
    ROUND(100.0 * sc.users_reached / vb.visit_count, 2) AS pct_of_initial_visitors
FROM stage_counts sc
JOIN visit_base vb ON sc.traffic_source = vb.traffic_source
ORDER BY sc.traffic_source, sc.stage_order;


-- ============================================================
-- Query 8: Conversion Rate by City
-- Why: Geographic segment analysis - which cities convert best?
-- ============================================================
WITH visitors AS (
    SELECT location, COUNT(DISTINCT user_id) AS total_visitors
    FROM funnel_events
    WHERE funnel_stage = 'Visit'
    GROUP BY location
),
purchasers AS (
    SELECT location, COUNT(DISTINCT user_id) AS total_purchasers
    FROM funnel_events
    WHERE funnel_stage = 'Purchase'
    GROUP BY location
)
SELECT
    v.location,
    v.total_visitors,
    COALESCE(p.total_purchasers, 0) AS total_purchasers,
    ROUND(100.0 * COALESCE(p.total_purchasers, 0) / v.total_visitors, 2) AS conversion_rate_pct
FROM visitors v
LEFT JOIN purchasers p ON v.location = p.location
ORDER BY conversion_rate_pct DESC;