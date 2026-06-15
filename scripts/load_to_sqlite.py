"""
load_to_sqlite.py
------------------
Loads the cleaned CSV dataset into a SQLite database
so we can run SQL queries against it.
"""

import pandas as pd
import sqlite3

# Load cleaned data
df = pd.read_csv("data/processed/ecommerce_funnel_clean.csv")

# Convert event_timestamp back to datetime (CSV stores as string)
df["event_timestamp"] = pd.to_datetime(df["event_timestamp"])

# Create (or connect to) SQLite database file
conn = sqlite3.connect("data/processed/funnel_analysis.db")

# Write DataFrame to a table called 'funnel_events'
# if_exists='replace' ensures we can re-run this script safely
df.to_sql("funnel_events", conn, if_exists="replace", index=False)

# Verify
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM funnel_events")
count = cursor.fetchone()[0]
print(f"Loaded {count} rows into 'funnel_events' table.")

cursor.execute("SELECT * FROM funnel_events LIMIT 5")
for row in cursor.fetchall():
    print(row)

conn.close()