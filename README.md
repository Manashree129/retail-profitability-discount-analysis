# Retail Profitability & Discount Strategy Analysis
**Business analysis case study | Microsoft Excel | Global Superstore, 2011–2014**

## Business problem
Sales alone do not show whether a retailer is making money. The purpose of this project is to identify discount levels, product groups and markets that need a profitability review, and translate the evidence into an actionable reporting and decision process.

## Scope and outcome
The supplied Global Superstore workbook covers 51,290 order lines, 25,035 distinct orders and 4,873 distinct customers. The original interactive sales dashboard is retained. An additional formula-driven Excel review workbook compares sales, profit, margin, discount bands and loss-making lines using the same source.

| KPI | Result |
|---|---:|
| Sales | 12,642,905.00 |
| Profit | 1,467,457.29 |
| Profit margin (total profit / total sales) | 11.61% |
| Loss-making order lines | 12,544 |
| Average line discount | 14.29% |

Monetary values are in source units. A line is a record, not necessarily an entire order.

## Key findings
- Medium discount (>20% to 50%) produced a total loss of **402,100.43**. High discount (>50%) produced a total loss of **412,581.66**.
- The Tables sub-category recorded 757,034.00 in sales but a loss of 64,083.39 (−8.47% margin).
- Furniture has a 6.94% margin, lower than Office Supplies (13.69%) and Technology (13.99%).
- APAC has the highest total sales; EMEA has the lowest margin (5.45%). Sales ranking and margin ranking are different.

These are historical associations, not proof that a discount caused a loss or that changing it would improve profit. The underlying cost, pricing, inventory and demand context would need review.

## Proposed business action
1. Pricing and category managers review the loss-making discount/product combinations in the candidate list before changing discounts.
2. Finance validates the cost and margin figures and agrees on a review threshold.
3. Run a limited promotion test with an agreed comparison group. Monitor sales, profit, margin and volume; do not roll out changes based on sales alone.

The proposed stakeholders and workflow are case-study design assumptions. No stakeholder interviews, policy deployment, approval or realised savings are claimed.

## Dashboard
[Open the additional analysis workbook](dashboard/Discount_Profitability_Review.xlsx)

![Discount profitability review](assets/discount_review.png)

[Original interactive dashboard](dashboard/Global_Superstore_Sales_Dashboard.xlsx) · [Original dashboard preview](assets/Dashboard.png) · [Original data quality report](assets/DataQuality.png)

## Repository guide
| File / folder | Purpose |
|---|---|
| `dashboard/` | Original dashboard and additional Excel profitability review |
| `analysis/` | Source-backed summaries, detailed review candidates, reconciliation checks and optional reproducibility script |
| [Business requirements](docs/business_requirements.md) | Stakeholders, scope, requirements, user stories and success criteria |
| [Process and recommendations](docs/process_and_actions.md) | Proposed current/future decision process and action plan |
| [Validation and UAT](docs/validation.md) | Data checks, metric definitions, traceability and acceptance tests |

## How to use
1. Open the original Excel workbook to explore sales with the existing slicers and PivotTables.
2. Open the additional review workbook. Start at **Overview**, then review Discount Review, Product Review, Market Review and Checks.
3. Open `analysis/review_candidates.csv` for market/sub-category/discount combinations, ordered by profit (lowest first).
4. Optional: rebuild the CSV evidence with Python 3 and the listed dependencies:
   ```bash
   pip install -r requirements.txt
   python analysis/validate_analysis.py
   ```
   This reads only the original workbook. It does not modify either dashboard. The additional workbook contains an aggregated source snapshot; see the validation document for refresh instructions.

## Source and attribution
The supplied base dashboard README credits **Manashree Rakhade** and identifies the dataset as Global Superstore from Kaggle. The supplied MIT license is retained unchanged. The source workbook and its previews are preserved; the additional analysis and requirements are a portfolio extension. Confirm that dataset redistribution terms permit the intended public GitHub upload.
