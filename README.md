# Data Analyst Technical Assessment

This repository contains a complete technical assessment submission for a Data Analyst role using a public customer purchase and campaign engagement dataset.

## Contents

- `marketing_campaign.csv` — raw dataset
- `analysis.py` — data cleaning, EDA, chart generation, and report creation
- `output/cleaned_marketing_campaign.csv` — cleaned dataset
- `output/charts/*.svg` — visualizations
- `output/insights_report.md` — written findings and business implications
- `output/dashboard.html` — bonus dashboard summary

## Tools Used

- Python (standard library only: `csv`, `datetime`, `statistics`)

## How To Run

1. Run the analysis:

   ```bash
   python3 analysis.py
   ```

2. Open outputs:

   - Report: `output/insights_report.md`
   - Dashboard: `output/dashboard.html`

## What This Analysis Covers

- Data cleaning and preparation
- Exploratory analysis of purchase behavior and campaign response
- At least 3 key business insights
- Visual support with charts
- Actionable recommendations for performance improvement

## Business Summary

The analysis indicates that income level is strongly linked to spending, campaign response differs significantly by household composition, and store purchases are still the dominant channel. Category concentration (especially wine and meat) creates clear opportunities for targeted upsell and promotion design.
