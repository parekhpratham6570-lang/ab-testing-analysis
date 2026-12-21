# E-Commerce Landing Page A/B Testing Analysis

## Project Overview
Analyzed an e-commerce A/B test dataset (`ab_test.csv`) comparing an old landing page (Control) against a new landing page (Treatment) to determine whether the new page significantly improves user conversion rates.

## Tools & Libraries
- **Python** (Pandas, Statsmodels, Matplotlib, Seaborn)
- **Statistics:** Two-Proportion Z-Test, 95% Confidence Intervals

## Methodology
1. **Data Cleaning:** Removed mismatched rows (control users seeing `new_page` and treatment users seeing `old_page`) and duplicate user IDs.
2. **Hypothesis Testing:**
   - **Null Hypothesis (H₀):** New page conversion rate = Old page conversion rate
   - **Alternative Hypothesis (H₁):** New page conversion rate ≠ Old page conversion rate
   - **Significance Level (α):** 0.05
3. **Visualization:** Compared conversion rates between both groups (`ab_test_results.png`).

## Results & Business Recommendation
![A/B Test Results](ab_test_results.png)

- **Decision:** Based on the Z-test p-value (`> 0.05`), there is **no statistically significant difference** between the old and new landing pages.
- **Recommendation:** Do **not** launch the new landing page yet. Keep the existing page and either redesign the test or analyze user segments/countries.
