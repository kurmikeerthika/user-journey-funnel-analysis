# Business Insights Report: User Journey Funnel Analysis
**E-Commerce Conversion Funnel — Visit → Signup → Add to Cart → Checkout → Purchase**

Prepared by: KURMI KEERTHIKA
Date: 15-06-2026
Dataset: 50,000 users, 118,000 funnel events (Jan–Mar 2025, synthetic data modeled on realistic e-commerce patterns)

---

## 1. Executive Summary

Out of **50,000 website visitors**, only **2,800 (5.60%)** completed a purchase. The single largest point of user loss occurs between **Add to Cart and Checkout**, where **65% of users with active purchase intent abandon the process** — representing the highest-impact opportunity for conversion improvement.

While **Mobile devices convert at the lowest rate (4.66%)**, they generate **~47% of total revenue** due to sheer traffic volume, making mobile checkout optimization the single highest-ROI initiative available.

**Paid Ads** brings the highest visitor volume (17,500) but the lowest conversion rate (3.66%), suggesting inefficient marketing spend. In contrast, **Organic Search (7.60%)** and **Email (7.25%)** convert nearly twice as effectively — and Email shows the strongest retention through every funnel stage.

---

## 2. The Funnel: Where Are We Losing Users?

| Stage | Users | % of Initial Visitors | Drop-off from Previous Stage |
|---|---|---|---|
| Visit | 50,000 | 100.00% | — |
| Signup | 21,000 | 42.00% | 58.00% |
| Add to Cart | 12,000 | 24.00% | 42.86% |
| Checkout | 4,200 | 8.40% | **65.00%** ⚠️ |
| Purchase | 2,800 | 5.60% | 33.33% |

### 🔴 Biggest Leakage Point: Add to Cart → Checkout (65% drop-off)

**Why this matters most:** Users who reach "Add to Cart" have already demonstrated strong purchase intent — they found a product they want and took a meaningful action. Losing 65% of these users at the very next step represents the **largest gap between intent and conversion** anywhere in the funnel.

**Likely reasons for this drop-off (based on common e-commerce UX research):**
1. **Forced account creation** — users asked to sign up (again) or fill lengthy forms before paying
2. **Hidden costs revealed late** — shipping fees, taxes, or handling charges shown only at checkout cause "sticker shock"
3. **Limited payment options** — lack of preferred payment methods (UPI, wallets, COD) common in the Indian market
4. **Complex/long checkout forms** — too many fields, no auto-fill, no address validation
5. **Trust concerns** — no visible security badges, unclear return/refund policy at the point of payment

---

## 3. Device Analysis: Mobile Paradox

| Device | Visitors | Purchasers | Conversion Rate | Revenue Contribution |
|---|---|---|---|---|
| Desktop | 15,000 | 1,100 | **7.33%** | 40.94% |
| Tablet | 5,000 | 320 | 6.40% | 11.32% |
| Mobile | 29,000 | 1,350 | 4.66% | **47.04%** |

### Key Finding: The "Mobile Paradox"
Mobile has the **lowest conversion rate** but is responsible for **the most total revenue** simply due to its dominant traffic share (58% of all visitors). This means:

- A **small percentage improvement** in mobile conversion would translate to a **disproportionately large revenue gain** compared to improving Desktop or Tablet.
- **Why mobile likely underperforms:** smaller screens make long checkout forms more tedious, mobile users are more likely to be browsing casually (lower intent at signup), and mobile payment flows often have more friction (redirects to banking apps, OTP delays).

**Recommendation:** Prioritize a **mobile-first checkout redesign** — this single initiative likely has the highest revenue impact of anything in this report.

---

## 4. Traffic Source Analysis: Spend Efficiency

| Traffic Source | Visitors | Purchasers | Conversion Rate | Signup Retention |
|---|---|---|---|---|
| Organic Search | 12,500 | 950 | **7.60%** | ~50% |
| Email | 4,000 | 290 | 7.25% | **60.00%** |
| Referral | 6,000 | 380 | 6.33% | ~48% |
| Social Media | 10,000 | 540 | 5.40% | ~45% |
| Paid Ads | 17,500 | 640 | **3.66%** | 33.00% |

### Key Finding: Paid Ads Inefficiency
Paid Ads brings in **40% more visitors than Organic Search** but converts at **less than half the rate**. This pattern often indicates:
- Ad targeting that attracts low-intent or "curious clicker" traffic (e.g., broad-match keywords, clickbait creatives)
- A landing page experience mismatch (ad promises don't match what users find)
- Higher bounce/bot traffic common with paid channels

### Key Finding: Email = Best Retention Channel
Email users retain at **60% through Signup** vs. Paid Ads' 33% — nearly double. Email traffic represents **existing, warm relationships** (subscribers), which explains both higher retention and higher average order value.

**Recommendation:** Reallocate 15-20% of Paid Ads budget toward (a) improving Organic Search/SEO investment and (b) expanding the Email subscriber base and campaign frequency — both channels already demonstrate superior unit economics.

---

## 5. Geographic Analysis: Where Is Revenue Concentrated?

| City | Visitors | Conversion Rate | Avg Order Value |
|---|---|---|---|
| Bangalore | 8,000 | 6.00% | ~₹2,300 |
| Mumbai | 9,000 | 5.89% | ~₹2,200 |
| Delhi | 8,000 | 5.75% | ~₹2,000 |
| Others | — | 4.5-5.5% | ₹1,500-1,900 |

### Key Finding: Metro Premium
Metro cities (Bangalore, Mumbai, Delhi) show both **higher conversion rates** and **higher average order values** compared to tier-2 cities (Ahmedabad, Kolkata, Chennai). The combination of **Email traffic + Metro location** produces the highest-value transactions (~₹2,600-2,760 AOV).

**Recommendation:** Consider city-tier-based marketing strategies — premium product placement and loyalty programs for metro users, while tier-2 cities may benefit from value-oriented promotions and COD payment options to build trust.

---

## 6. Customer Segmentation: Who Are Our Users?

Using K-Means clustering on funnel depth, spend, and device type, we identified 4 distinct segments:

| Segment | % of Users | Description |
|---|---|---|
| Bounced Visitors | 37% | Visited once, never engaged further |
| Early Drop-offs | 28% | Signed up but abandoned before adding to cart |
| Cart Abandoners | 19% | Added to cart (high intent) but didn't purchase |
| Converted Customers | 16% | Completed the full funnel |

### Key Finding: "Cart Abandoners" = Highest-Priority Recovery Segment
This group (19% of all users, ~9,500 people) has **already shown product interest** — they are the closest to converting of any non-purchasing segment. A targeted intervention (cart abandonment email, retargeting ad, or limited-time discount) has a much higher expected ROI than trying to convert "Bounced Visitors" who showed minimal engagement.

---

## 7. Prioritized Recommendations (Impact vs. Effort)

| Recommendation | Expected Impact | Implementation Effort | Priority |
|---|---|---|---|
| Simplify Mobile Checkout Flow | Very High | Medium | 🔴 P1 |
| Cart Abandonment Retargeting Campaign | High | Low-Medium | 🔴 P1 |
| Add Trust Badges & Display Total Cost Early | High | Low | 🟠 P2 |
| Introduce Guest Checkout | Very High | Medium-High | 🟠 P2 |
| Reallocate Paid Ads Budget to Organic/Email | Medium-High | Low | 🟡 P3 |
| City-Tier-Based Marketing Strategy | Medium | Medium | 🟡 P3 |

---

## 8. Summary: The Story in One Paragraph

> Of 50,000 visitors, only 5.6% become customers — and the single biggest reason is a 65% abandonment rate between Add to Cart and Checkout, indicating a checkout experience problem rather than a product interest problem. Mobile users, who make up 58% of traffic and 47% of revenue, convert worst of all devices — making mobile checkout optimization the highest-leverage fix available. Marketing spend is currently inefficient: Paid Ads drives the most traffic but the weakest conversion, while Organic Search and Email — lower cost, higher-intent channels — convert nearly twice as well. Addressing the checkout experience (especially on mobile), retargeting the 19% of users who abandoned their cart, and reallocating ad spend toward higher-performing channels represent the three highest-impact, most actionable opportunities identified in this analysis.

---

## 9. Methodology Note

This analysis used a synthetically generated dataset (50,000 users, ~118,000 funnel events) designed to simulate realistic e-commerce behavior patterns, including device-based friction, channel-based conversion differences, and city-level purchasing power variation. Data was cleaned (duplicates removed, text standardized, missing values handled, outliers capped via IQR method) before analysis. SQL was used for aggregate metrics and segment analysis; Python (pandas, scikit-learn) for EDA, cohort analysis, and clustering; Power BI for the interactive dashboard.