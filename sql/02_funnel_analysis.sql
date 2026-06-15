-- ============================================================
-- Query 1: Total Unique Users
-- Why: This is our denominator for ALL conversion rate calculations
-- ============================================================
SELECT COUNT(DISTINCT user_id) AS total_users
FROM funnel_events;

-- ============================================================
-- Query 2: Funnel Stage Counts
-- Why: This is the core of the funnel - shows the "shape" of the funnel
-- We count DISTINCT users per stage (a user has at most 1 row per stage)
-- ============================================================
SELECT
    funnel_stage,
    COUNT(DISTINCT user_id) AS users_reached
FROM funnel_events
GROUP BY funnel_stage
ORDER BY
    CASE funnel_stage
        WHEN 'Visit' THEN 1
        WHEN 'Signup' THEN 2
        WHEN 'Add to Cart' THEN 3
        WHEN 'Checkout' THEN 4
        WHEN 'Purchase' THEN 5
    END;

    -- ============================================================
-- Query 3: Stage-to-Stage Conversion & Drop-off Rates
-- Why: Shows WHERE in the funnel users are leaving (the leakage point)
--
-- Logic: We use a CTE (Common Table Expression) to get counts per stage,
-- then use LAG() window function to compare each stage to the PREVIOUS
-- stage's count.
-- ============================================================
WITH stage_counts AS (
    SELECT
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
    GROUP BY funnel_stage
)
SELECT
    funnel_stage,
    users_reached,
    LAG(users_reached) OVER (ORDER BY stage_order) AS previous_stage_users,

    -- Conversion rate from previous stage to this stage
    ROUND(
        100.0 * users_reached / LAG(users_reached) OVER (ORDER BY stage_order),
        2
    ) AS conversion_rate_pct,

    -- Drop-off rate from previous stage to this stage
    ROUND(
        100.0 * (LAG(users_reached) OVER (ORDER BY stage_order) - users_reached)
        / LAG(users_reached) OVER (ORDER BY stage_order),
        2
    ) AS dropoff_rate_pct

FROM stage_counts
ORDER BY stage_order;

-- ============================================================
-- Query 4: Overall Conversion Rate
-- Why: The single most important "headline" business metric -
-- what % of all visitors ultimately become paying customers
-- ============================================================
SELECT
    (SELECT COUNT(DISTINCT user_id) FROM funnel_events WHERE funnel_stage = 'Visit') AS total_visitors,
    (SELECT COUNT(DISTINCT user_id) FROM funnel_events WHERE funnel_stage = 'Purchase') AS total_purchasers,
    ROUND(
        100.0 *
        (SELECT COUNT(DISTINCT user_id) FROM funnel_events WHERE funnel_stage = 'Purchase')
        /
        (SELECT COUNT(DISTINCT user_id) FROM funnel_events WHERE funnel_stage = 'Visit'),
        2
    ) AS overall_conversion_rate_pct;