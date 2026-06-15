-- ============================================================
-- 01_create_table.sql
-- Schema documentation for the funnel_events table
-- ============================================================

CREATE TABLE IF NOT EXISTS funnel_events (
    user_id          INTEGER NOT NULL,        -- Unique identifier for each user
    event_timestamp  DATETIME NOT NULL,        -- When the funnel event occurred
    device_type      TEXT NOT NULL,            -- Mobile / Desktop / Tablet / Unknown
    location         TEXT NOT NULL,            -- Indian city, or 'Unknown'
    traffic_source   TEXT NOT NULL,            -- Marketing channel
    funnel_stage     TEXT NOT NULL,            -- Visit / Signup / Add to Cart / Checkout / Purchase
    purchase_amount  REAL                      -- NULL unless funnel_stage = 'Purchase'
);

-- Index to speed up filtering by funnel_stage (used in almost every query)
CREATE INDEX IF NOT EXISTS idx_funnel_stage ON funnel_events(funnel_stage);

-- Index to speed up segment analysis
CREATE INDEX IF NOT EXISTS idx_device_type ON funnel_events(device_type);
CREATE INDEX IF NOT EXISTS idx_traffic_source ON funnel_events(traffic_source);
CREATE INDEX IF NOT EXISTS idx_location ON funnel_events(location);