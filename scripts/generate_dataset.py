"""
generate_dataset.py
--------------------
Generates a synthetic e-commerce user journey funnel dataset.

Funnel stages: Visit -> Signup -> Add to Cart -> Checkout -> Purchase

Author: [Your Name]
Project: User Journey Funnel Analysis
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# ---------------------------------------------------------
# STEP 0: CONFIGURATION
# ---------------------------------------------------------
# Setting a random seed ensures REPRODUCIBILITY.
# Anyone running this script will get the EXACT same dataset.
np.random.seed(42)
random.seed(42)

NUM_USERS = 50000

CITIES = ["Mumbai", "Delhi", "Bangalore", "Hyderabad",
          "Chennai", "Pune", "Kolkata", "Ahmedabad"]

# Weighted so metro cities (Mumbai, Delhi, Bangalore) get more users
CITY_WEIGHTS = [0.18, 0.16, 0.16, 0.12, 0.10, 0.10, 0.10, 0.08]

DEVICES = ["Mobile", "Desktop", "Tablet"]
# Mobile dominates traffic, as in real e-commerce apps
DEVICE_WEIGHTS = [0.60, 0.30, 0.10]

TRAFFIC_SOURCES = ["Organic Search", "Paid Ads", "Social Media", "Referral", "Email"]
# Paid Ads brings the MOST traffic (volume), Email brings the least
TRAFFIC_WEIGHTS = [0.25, 0.35, 0.20, 0.12, 0.08]

FUNNEL_STAGES = ["Visit", "Signup", "Add to Cart", "Checkout", "Purchase"]

# ---------------------------------------------------------
# STEP 1: BASE STAGE-TO-STAGE CONVERSION PROBABILITIES
# ---------------------------------------------------------
# These are the "default" probabilities of moving from one
# stage to the next, BEFORE applying device/traffic modifiers.
#
# Designed so that:
#   - Add to Cart -> Checkout has the LOWEST base rate
#     (the major leakage point requested)
BASE_CONVERSION = {
    "Visit_to_Signup": 0.45,
    "Signup_to_AddToCart": 0.55,
    "AddToCart_to_Checkout": 0.35,   # <-- Major leakage point
    "Checkout_to_Purchase": 0.65,
}

# ---------------------------------------------------------
# STEP 2: MODIFIERS BASED ON DEVICE TYPE
# ---------------------------------------------------------
# Mobile users drop off MORE at Signup and Checkout.
# These are ADDED to the base probability (can be negative).
DEVICE_MODIFIERS = {
    "Mobile":  {"Visit_to_Signup": -0.10, "Signup_to_AddToCart": 0.00,
                "AddToCart_to_Checkout": -0.10, "Checkout_to_Purchase": 0.00},
    "Desktop": {"Visit_to_Signup": 0.05,  "Signup_to_AddToCart": 0.03,
                "AddToCart_to_Checkout": 0.05,  "Checkout_to_Purchase": 0.05},
    "Tablet":  {"Visit_to_Signup": 0.02,  "Signup_to_AddToCart": 0.00,
                "AddToCart_to_Checkout": 0.00,  "Checkout_to_Purchase": 0.00},
}

# ---------------------------------------------------------
# STEP 3: MODIFIERS BASED ON TRAFFIC SOURCE
# ---------------------------------------------------------
# Organic Search -> highest conversion overall
# Paid Ads -> high traffic, but LOWER conversion at every stage
# Email -> highest retention (best modifiers across the board)
TRAFFIC_MODIFIERS = {
    "Organic Search": {"Visit_to_Signup": 0.10, "Signup_to_AddToCart": 0.08,
                        "AddToCart_to_Checkout": 0.08, "Checkout_to_Purchase": 0.08},
    "Paid Ads":       {"Visit_to_Signup": -0.08, "Signup_to_AddToCart": -0.05,
                        "AddToCart_to_Checkout": -0.05, "Checkout_to_Purchase": -0.05},
    "Social Media":   {"Visit_to_Signup": -0.02, "Signup_to_AddToCart": 0.00,
                        "AddToCart_to_Checkout": -0.02, "Checkout_to_Purchase": 0.00},
    "Referral":       {"Visit_to_Signup": 0.03,  "Signup_to_AddToCart": 0.02,
                        "AddToCart_to_Checkout": 0.00,  "Checkout_to_Purchase": 0.02},
    "Email":          {"Visit_to_Signup": 0.12,  "Signup_to_AddToCart": 0.10,
                        "AddToCart_to_Checkout": 0.10, "Checkout_to_Purchase": 0.10},
}

# ---------------------------------------------------------
# STEP 4: PURCHASE AMOUNT CONFIGURATION
# ---------------------------------------------------------
# Base average order value per city (in INR).
# Metro cities (Mumbai, Bangalore, Delhi) -> higher AOV
CITY_AOV = {
    "Mumbai": 2200, "Delhi": 2000, "Bangalore": 2300, "Hyderabad": 1800,
    "Chennai": 1700, "Pune": 1900, "Kolkata": 1600, "Ahmedabad": 1500,
}

# Traffic source multiplier on AOV
# Email users spend more on average (loyal, high-intent)
TRAFFIC_AOV_MULTIPLIER = {
    "Organic Search": 1.05,
    "Paid Ads": 0.90,
    "Social Media": 0.95,
    "Referral": 1.00,
    "Email": 1.20,
}


def clamp(value, low=0.02, high=0.98):
    """Keep probabilities within a realistic [low, high] range."""
    return max(low, min(high, value))


def get_transition_probability(transition_name, device, traffic_source):
    """
    Calculates the final probability of a user moving to the next funnel
    stage, by combining:
       base probability + device modifier + traffic source modifier
    """
    base = BASE_CONVERSION[transition_name]
    device_mod = DEVICE_MODIFIERS[device][transition_name]
    traffic_mod = TRAFFIC_MODIFIERS[traffic_source][transition_name]
    final_prob = base + device_mod + traffic_mod
    return clamp(final_prob)


def generate_purchase_amount(city, traffic_source):
    """
    Generates a realistic purchase amount using a normal distribution
    centered around the city's average order value, adjusted by the
    traffic source multiplier.
    """
    base_aov = CITY_AOV[city]
    multiplier = TRAFFIC_AOV_MULTIPLIER[traffic_source]
    mean_value = base_aov * multiplier
    # Standard deviation = 25% of mean, for realistic spread
    std_dev = mean_value * 0.25
    amount = np.random.normal(loc=mean_value, scale=std_dev)
    # Purchase amounts can't be negative or zero
    return round(max(amount, 199), 2)


# ---------------------------------------------------------
# STEP 5: MAIN GENERATION LOOP
# ---------------------------------------------------------
def generate_dataset(num_users=NUM_USERS):
    """
    Main function: generates one row per funnel event per user
    (a user can appear in 1 to 5 rows depending on how far they go).
    """
    rows = []
    start_date = datetime(2025, 1, 1)  # Project "starts" on this date

    for user_id in range(100000, 100000 + num_users):
        # --- Assign user profile attributes ---
        device = np.random.choice(DEVICES, p=DEVICE_WEIGHTS)
        traffic_source = np.random.choice(TRAFFIC_SOURCES, p=TRAFFIC_WEIGHTS)
        location = np.random.choice(CITIES, p=CITY_WEIGHTS)

        # --- Random base timestamp for the "Visit" event ---
        # Spread visits across a 90-day period (Jan 1 - Mar 31, 2025)
        random_offset_minutes = random.randint(0, 90 * 24 * 60)
        current_timestamp = start_date + timedelta(minutes=random_offset_minutes)

        # --- STAGE 1: Visit (everyone gets this) ---
        rows.append({
            "user_id": user_id,
            "event_timestamp": current_timestamp,
            "device_type": device,
            "location": location,
            "traffic_source": traffic_source,
            "funnel_stage": "Visit",
            "purchase_amount": np.nan
        })

        # --- Define the sequence of transitions to attempt ---
        transitions = [
            ("Visit_to_Signup", "Signup"),
            ("Signup_to_AddToCart", "Add to Cart"),
            ("AddToCart_to_Checkout", "Checkout"),
            ("Checkout_to_Purchase", "Purchase"),
        ]

        # --- Walk through the funnel one stage at a time ---
        for transition_name, next_stage in transitions:
            prob = get_transition_probability(transition_name, device, traffic_source)

            # Roll the dice: does this user progress?
            if np.random.random() < prob:
                # User progresses -> add time delta (5 mins to 2 days)
                delta_minutes = random.randint(5, 2 * 24 * 60)
                current_timestamp = current_timestamp + timedelta(minutes=delta_minutes)

                purchase_amount = np.nan
                if next_stage == "Purchase":
                    purchase_amount = generate_purchase_amount(location, traffic_source)

                rows.append({
                    "user_id": user_id,
                    "event_timestamp": current_timestamp,
                    "device_type": device,
                    "location": location,
                    "traffic_source": traffic_source,
                    "funnel_stage": next_stage,
                    "purchase_amount": purchase_amount
                })
            else:
                # User drops off -> stop generating further stages
                break

    df = pd.DataFrame(rows)
    return df


# ---------------------------------------------------------
# STEP 6: INJECT REALISTIC DATA QUALITY ISSUES
# ---------------------------------------------------------
def inject_data_quality_issues(df):
    """
    Takes a clean DataFrame and injects realistic messiness:
      - Missing values in 'location' and 'device_type'
      - Duplicate rows
      - Inconsistent text formatting in 'device_type' and 'traffic_source'
      - A few extreme outlier purchase amounts
    """
    df = df.copy()
    n = len(df)

    # --- 1. Missing values (~2% in location, ~2% in device_type) ---
    missing_location_idx = np.random.choice(n, size=int(n * 0.02), replace=False)
    df.loc[missing_location_idx, "location"] = np.nan

    missing_device_idx = np.random.choice(n, size=int(n * 0.02), replace=False)
    df.loc[missing_device_idx, "device_type"] = np.nan

    # --- 2. Inconsistent text formatting (~5% of device_type and traffic_source) ---
    def mess_up_text(value):
        if pd.isna(value):
            return value
        choice = random.random()
        if choice < 0.33:
            return value.upper()
        elif choice < 0.66:
            return value.lower()
        else:
            return f" {value} "  # extra whitespace

    messy_device_idx = np.random.choice(n, size=int(n * 0.05), replace=False)
    df.loc[messy_device_idx, "device_type"] = df.loc[messy_device_idx, "device_type"].apply(mess_up_text)

    messy_traffic_idx = np.random.choice(n, size=int(n * 0.05), replace=False)
    df.loc[messy_traffic_idx, "traffic_source"] = df.loc[messy_traffic_idx, "traffic_source"].apply(mess_up_text)

    # --- 3. Duplicate rows (~1% of dataset duplicated) ---
    dup_sample = df.sample(frac=0.01, random_state=42)
    df = pd.concat([df, dup_sample], ignore_index=True)

    # --- 4. Outlier purchase amounts (a handful of extreme values) ---
    purchase_idx = df[df["funnel_stage"] == "Purchase"].index
    outlier_idx = np.random.choice(purchase_idx, size=10, replace=False)
    df.loc[outlier_idx, "purchase_amount"] = df.loc[outlier_idx, "purchase_amount"] * np.random.uniform(15, 25)

    # Shuffle rows so duplicates/outliers aren't all at the bottom
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)

    return df


# ---------------------------------------------------------
# STEP 7: RUN EVERYTHING & SAVE TO CSV
# ---------------------------------------------------------
if __name__ == "__main__":
    print("Generating clean dataset...")
    df_clean = generate_dataset(NUM_USERS)
    print(f"Clean dataset generated: {len(df_clean)} rows")

    print("Injecting data quality issues...")
    df_final = inject_data_quality_issues(df_clean)
    print(f"Final dataset (with issues): {len(df_final)} rows")

    output_path = "data/raw/ecommerce_funnel_raw.csv"
    df_final.to_csv(output_path, index=False)
    print(f"Saved to: {output_path}")

    # --- Quick summary printed to console ---
    print("\n--- FUNNEL STAGE COUNTS (raw, includes messy data) ---")
    print(df_final["funnel_stage"].value_counts())

    print("\n--- SAMPLE ROWS ---")
    print(df_final.head(10))