# Insights Report

## Dataset
- Source: Public marketing campaign / customer personality dataset
- Rows analyzed: 2,240
- Unique customers: 2,240

## Data Preparation
- Parsed customer enrollment dates and removed duplicated customer IDs (kept latest profile).
- Standardized marital labels into `Partnered` and `Single`.
- Imputed missing income values using median income by education level, then global median fallback.
- Created derived fields: `Total_Spend`, `Total_Purchases`, `Total_Children`, `Age_2014`, `Campaign_Accepts_Total`, `Tenure_Days`.

## Key Insights
1. **Income strongly correlates with spending**
   - Correlation (Income vs Total_Spend): **0.66**
   - Meaning: higher-income segments drive disproportionate spend.

2. **Households without children are more campaign-responsive**
   - No children response rate: **26.5%**
   - With children response rate: **10.3%**
   - Lift: **16.2%**

3. **Store remains the strongest conversion channel**
   - Top channel: **Store** at **46.2%** of all purchases.

4. **Category spend is concentrated**
   - Wine share: **50.2%**
   - Meat share: **27.6%**

## What this means for the business

These findings suggest the business should focus on **targeted marketing and channel optimization** rather than broad, one-size-fits-all campaigns. Higher-income customers contribute much more to total spend, so premium offers and loyalty programs for this segment can drive strong revenue gains. Customers without children respond far better to campaigns, which means message personalization by household type can improve conversion rates. Since store purchases still make up the largest share of transactions, digital channels should be used mainly to influence and drive in-store buying. Finally, because spending is concentrated in wine and meat, category-led promotions and cross-sell bundles around these products are likely to deliver the biggest short-term performance lift.

## Recommendations
1. Prioritize higher-income cohorts for premium bundles and loyalty nudges.
2. Segment campaign strategy by family status (children vs no children).
3. Improve omnichannel flow: use digital channels to increase high-intent store visits.
4. Run category-focused promotions around wine and meat with complementary cross-sell offers.
