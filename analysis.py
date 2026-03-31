import csv
import math
from datetime import datetime
from pathlib import Path
from statistics import mean, median


ROOT = Path(__file__).parent
DATA_PATH = ROOT / "marketing_campaign.csv"
OUTPUT_DIR = ROOT / "output"
CHARTS_DIR = OUTPUT_DIR / "charts"


def to_int(value, default=0):
    try:
        return int(float(value))
    except Exception:
        return default


def to_float(value):
    try:
        return float(value)
    except Exception:
        return None


def parse_date(value):
    try:
        return datetime.strptime(value, "%d-%m-%Y")
    except Exception:
        return None


def pearson_corr(xs, ys):
    if not xs or not ys or len(xs) != len(ys):
        return 0.0
    mx = mean(xs)
    my = mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den_x = math.sqrt(sum((x - mx) ** 2 for x in xs))
    den_y = math.sqrt(sum((y - my) ** 2 for y in ys))
    if den_x == 0 or den_y == 0:
        return 0.0
    return num / (den_x * den_y)


def write_bar_svg(title, labels, values, out_path, x_label, y_label):
    width, height = 860, 480
    left, right, top, bottom = 70, 40, 60, 70
    plot_w = width - left - right
    plot_h = height - top - bottom
    vmax = max(values) if values else 1
    bar_w = plot_w / max(len(values), 1) * 0.55
    gap = plot_w / max(len(values), 1)

    bars = []
    ticks = []
    for i, (label, value) in enumerate(zip(labels, values)):
        h = 0 if vmax == 0 else (value / vmax) * (plot_h - 20)
        x = left + i * gap + (gap - bar_w) / 2
        y = top + plot_h - h
        bars.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" height="{h:.1f}" fill="#4c78a8"/>')
        bars.append(f'<text x="{x + bar_w/2:.1f}" y="{y - 6:.1f}" text-anchor="middle" font-size="12">{value:.1f}</text>')
        ticks.append(f'<text x="{x + bar_w/2:.1f}" y="{height - 30}" text-anchor="middle" font-size="12">{label}</text>')

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">
<rect width="100%" height="100%" fill="white"/>
<text x="{width/2}" y="30" text-anchor="middle" font-size="20" font-family="Arial">{title}</text>
<line x1="{left}" y1="{top + plot_h}" x2="{width - right}" y2="{top + plot_h}" stroke="#333"/>
<line x1="{left}" y1="{top}" x2="{left}" y2="{top + plot_h}" stroke="#333"/>
<text x="{width/2}" y="{height - 8}" text-anchor="middle" font-size="13" font-family="Arial">{x_label}</text>
<text x="18" y="{height/2}" text-anchor="middle" font-size="13" font-family="Arial" transform="rotate(-90 18 {height/2})">{y_label}</text>
{''.join(bars)}
{''.join(ticks)}
</svg>"""
    out_path.write_text(svg, encoding="utf-8")


def write_scatter_svg(title, points, out_path, x_label, y_label):
    width, height = 860, 480
    left, right, top, bottom = 70, 40, 60, 70
    plot_w = width - left - right
    plot_h = height - top - bottom
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)

    def scale_x(x):
        if max_x == min_x:
            return left + plot_w / 2
        return left + (x - min_x) / (max_x - min_x) * plot_w

    def scale_y(y):
        if max_y == min_y:
            return top + plot_h / 2
        return top + plot_h - (y - min_y) / (max_y - min_y) * plot_h

    circles = []
    for x, y in points:
        circles.append(f'<circle cx="{scale_x(x):.1f}" cy="{scale_y(y):.1f}" r="3" fill="#f58518" opacity="0.5"/>')

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">
<rect width="100%" height="100%" fill="white"/>
<text x="{width/2}" y="30" text-anchor="middle" font-size="20" font-family="Arial">{title}</text>
<line x1="{left}" y1="{top + plot_h}" x2="{width - right}" y2="{top + plot_h}" stroke="#333"/>
<line x1="{left}" y1="{top}" x2="{left}" y2="{top + plot_h}" stroke="#333"/>
<text x="{width/2}" y="{height - 8}" text-anchor="middle" font-size="13" font-family="Arial">{x_label}</text>
<text x="18" y="{height/2}" text-anchor="middle" font-size="13" font-family="Arial" transform="rotate(-90 18 {height/2})">{y_label}</text>
<text x="{left}" y="{top + plot_h + 18}" font-size="11" font-family="Arial">{min_x:.0f}</text>
<text x="{width - right}" y="{top + plot_h + 18}" text-anchor="end" font-size="11" font-family="Arial">{max_x:.0f}</text>
<text x="{left - 8}" y="{top + plot_h}" text-anchor="end" font-size="11" font-family="Arial">{min_y:.0f}</text>
<text x="{left - 8}" y="{top + 12}" text-anchor="end" font-size="11" font-family="Arial">{max_y:.0f}</text>
{''.join(circles)}
</svg>"""
    out_path.write_text(svg, encoding="utf-8")


def load_and_clean():
    with DATA_PATH.open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    status_map = {
        "Married": "Partnered",
        "Together": "Partnered",
        "Single": "Single",
        "Divorced": "Single",
        "Widow": "Single",
        "YOLO": "Single",
        "Absurd": "Single",
        "Alone": "Single",
    }

    income_by_edu = {}
    for row in rows:
        inc = to_float(row.get("Income", ""))
        if inc is not None:
            income_by_edu.setdefault(row["Education"], []).append(inc)
    edu_medians = {k: median(v) for k, v in income_by_edu.items()}
    global_income_median = median([to_float(r["Income"]) for r in rows if to_float(r["Income"]) is not None])

    cleaned_by_id = {}
    for row in rows:
        dt = parse_date(row["Dt_Customer"])
        customer_id = row["ID"]
        existing = cleaned_by_id.get(customer_id)
        if existing and existing["Dt_Customer_obj"] and dt and existing["Dt_Customer_obj"] >= dt:
            continue

        income = to_float(row.get("Income", ""))
        if income is None:
            income = edu_medians.get(row["Education"], global_income_median)

        spend_cols = ["MntWines", "MntFruits", "MntMeatProducts", "MntFishProducts", "MntSweetProducts", "MntGoldProds"]
        purchase_cols = ["NumWebPurchases", "NumCatalogPurchases", "NumStorePurchases"]
        campaign_cols = ["AcceptedCmp1", "AcceptedCmp2", "AcceptedCmp3", "AcceptedCmp4", "AcceptedCmp5", "Response"]

        total_spend = sum(to_int(row[c]) for c in spend_cols)
        total_purchases = sum(to_int(row[c]) for c in purchase_cols)
        total_children = to_int(row["Kidhome"]) + to_int(row["Teenhome"])
        campaign_accepts_total = sum(to_int(row[c]) for c in campaign_cols)

        cleaned = dict(row)
        cleaned["Income"] = f"{income:.2f}"
        cleaned["Marital_Group"] = status_map.get(row["Marital_Status"], "Other")
        cleaned["Total_Spend"] = str(total_spend)
        cleaned["Total_Purchases"] = str(total_purchases)
        cleaned["Total_Children"] = str(total_children)
        cleaned["Age_2014"] = str(2014 - to_int(row["Year_Birth"]))
        cleaned["Campaign_Accepts_Total"] = str(campaign_accepts_total)
        cleaned["Responded_Any_Campaign"] = "1" if campaign_accepts_total > 0 else "0"
        cleaned["Dt_Customer_obj"] = dt
        cleaned_by_id[customer_id] = cleaned

    cleaned_rows = list(cleaned_by_id.values())
    max_dt = max(r["Dt_Customer_obj"] for r in cleaned_rows if r["Dt_Customer_obj"] is not None)
    for row in cleaned_rows:
        dt = row["Dt_Customer_obj"]
        row["Tenure_Days"] = str((max_dt - dt).days if dt else 0)
        row.pop("Dt_Customer_obj", None)

    return cleaned_rows


def analyze_and_export(rows):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)

    fieldnames = list(rows[0].keys())
    with (OUTPUT_DIR / "cleaned_marketing_campaign.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    incomes = [to_float(r["Income"]) for r in rows]
    spends = [to_float(r["Total_Spend"]) for r in rows]
    responses = [to_int(r["Response"]) for r in rows]

    corr = pearson_corr(incomes, spends)
    no_children_resp = mean([to_int(r["Response"]) for r in rows if to_int(r["Total_Children"]) == 0])
    with_children_resp = mean([to_int(r["Response"]) for r in rows if to_int(r["Total_Children"]) > 0])

    channel_totals = {
        "Web": sum(to_int(r["NumWebPurchases"]) for r in rows),
        "Catalog": sum(to_int(r["NumCatalogPurchases"]) for r in rows),
        "Store": sum(to_int(r["NumStorePurchases"]) for r in rows),
    }
    top_channel = max(channel_totals, key=channel_totals.get)
    top_channel_share = channel_totals[top_channel] / sum(channel_totals.values())

    product_totals = {
        "Wines": sum(to_int(r["MntWines"]) for r in rows),
        "Fruits": sum(to_int(r["MntFruits"]) for r in rows),
        "Meat": sum(to_int(r["MntMeatProducts"]) for r in rows),
        "Fish": sum(to_int(r["MntFishProducts"]) for r in rows),
        "Sweets": sum(to_int(r["MntSweetProducts"]) for r in rows),
        "Gold": sum(to_int(r["MntGoldProds"]) for r in rows),
    }
    total_spend_all = sum(spends)
    wines_share = product_totals["Wines"] / total_spend_all
    meat_share = product_totals["Meat"] / total_spend_all

    write_scatter_svg(
        "Income vs Total Spend",
        list(zip(incomes, spends)),
        CHARTS_DIR / "income_vs_spend.svg",
        "Income",
        "Total Spend",
    )
    write_bar_svg(
        "Campaign Response by Household Type",
        ["No Children", "Has Children"],
        [no_children_resp * 100, with_children_resp * 100],
        CHARTS_DIR / "response_by_children.svg",
        "Household Type",
        "Response Rate (%)",
    )
    write_bar_svg(
        "Purchase Volume by Channel",
        list(channel_totals.keys()),
        [float(v) for v in channel_totals.values()],
        CHARTS_DIR / "purchase_channel_mix.svg",
        "Purchase Channel",
        "Total Purchases",
    )
    write_bar_svg(
        "Spend Share by Product Category (%)",
        list(product_totals.keys()),
        [v / total_spend_all * 100 for v in product_totals.values()],
        CHARTS_DIR / "product_spend_share.svg",
        "Product Category",
        "Share of Total Spend (%)",
    )

    report = f"""# Insights Report

## Dataset
- Source: Public marketing campaign / customer personality dataset
- Rows analyzed: {len(rows):,}
- Unique customers: {len(rows):,}

## Data Preparation
- Parsed customer enrollment dates and removed duplicated customer IDs (kept latest profile).
- Standardized marital labels into `Partnered` and `Single`.
- Imputed missing income values using median income by education level, then global median fallback.
- Created derived fields: `Total_Spend`, `Total_Purchases`, `Total_Children`, `Age_2014`, `Campaign_Accepts_Total`, `Tenure_Days`.

## Key Insights
1. **Income strongly correlates with spending**
   - Correlation (Income vs Total_Spend): **{corr:.2f}**
   - Meaning: higher-income segments drive disproportionate spend.

2. **Households without children are more campaign-responsive**
   - No children response rate: **{no_children_resp:.1%}**
   - With children response rate: **{with_children_resp:.1%}**
   - Lift: **{(no_children_resp - with_children_resp):.1%}**

3. **Store remains the strongest conversion channel**
   - Top channel: **{top_channel}** at **{top_channel_share:.1%}** of all purchases.

4. **Category spend is concentrated**
   - Wine share: **{wines_share:.1%}**
   - Meat share: **{meat_share:.1%}**

## What this means for the business

These findings suggest the business should focus on **targeted marketing and channel optimization** rather than broad, one-size-fits-all campaigns. Higher-income customers contribute much more to total spend, so premium offers and loyalty programs for this segment can drive strong revenue gains. Customers without children respond far better to campaigns, which means message personalization by household type can improve conversion rates. Since store purchases still make up the largest share of transactions, digital channels should be used mainly to influence and drive in-store buying. Finally, because spending is concentrated in wine and meat, category-led promotions and cross-sell bundles around these products are likely to deliver the biggest short-term performance lift.

## Recommendations
1. Prioritize higher-income cohorts for premium bundles and loyalty nudges.
2. Segment campaign strategy by family status (children vs no children).
3. Improve omnichannel flow: use digital channels to increase high-intent store visits.
4. Run category-focused promotions around wine and meat with complementary cross-sell offers.
"""
    (OUTPUT_DIR / "insights_report.md").write_text(report, encoding="utf-8")

    dashboard = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Customer Dashboard</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 24px; background: #f7f9fc; color: #1f2d3d; }}
    .kpis {{ display: grid; grid-template-columns: repeat(4, minmax(160px, 1fr)); gap: 12px; margin-bottom: 20px; }}
    .card {{ background: #fff; border-radius: 10px; padding: 14px; box-shadow: 0 1px 5px rgba(0,0,0,.08); }}
    .label {{ color: #637282; font-size: 13px; }}
    .value {{ font-size: 24px; font-weight: 700; }}
    .charts {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }}
    img {{ width: 100%; background: #fff; border-radius: 10px; box-shadow: 0 1px 5px rgba(0,0,0,.08); }}
  </style>
</head>
<body>
  <h1>Customer Purchase and Campaign Dashboard</h1>
  <div class="kpis">
    <div class="card"><div class="label">Customers</div><div class="value">{len(rows):,}</div></div>
    <div class="card"><div class="label">Total Spend</div><div class="value">{total_spend_all:,.0f}</div></div>
    <div class="card"><div class="label">Avg Spend</div><div class="value">{mean(spends):,.1f}</div></div>
    <div class="card"><div class="label">Response Rate</div><div class="value">{mean(responses):.1%}</div></div>
  </div>
  <div class="charts">
    <img src="charts/income_vs_spend.svg" alt="Income vs spend"/>
    <img src="charts/response_by_children.svg" alt="Response by children"/>
    <img src="charts/purchase_channel_mix.svg" alt="Channel mix"/>
    <img src="charts/product_spend_share.svg" alt="Product share"/>
  </div>
</body>
</html>
"""
    (OUTPUT_DIR / "dashboard.html").write_text(dashboard, encoding="utf-8")


def main():
    cleaned_rows = load_and_clean()
    analyze_and_export(cleaned_rows)
    print("Analysis complete. Outputs saved in ./output")


if __name__ == "__main__":
    main()
