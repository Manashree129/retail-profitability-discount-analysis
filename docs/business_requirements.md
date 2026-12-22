# Business requirements — discount profitability review

## Context and business objective
The historical retailer has positive overall profit but loss-making discount levels and product groups. A useful review should show which combinations require investigation before changing promotion policies. This case study proposes a reporting solution; it does not document an actual company's internal policy or stakeholder meetings.

**Objective:** Make it possible to recognise loss-making areas, prioritise review and evaluate any later discount change using profit as well as sales.

## Intended users
| Stakeholder (proposed role) | Need | Responsibility in proposed process |
|---|---|---|
| Pricing manager | Discount-level and product-level margin | Decide which promotions need review |
| Category manager | Product and market breakdown | Investigate product mix and operational context |
| Finance analyst | Reconciled sales, profit and margin | Validate definitions and financial data |
| Business analyst | Requirements, exception list and evidence | Maintain reporting rules and follow up actions |

## Scope
**In scope:** historical sales/profit, discount bands, category/sub-category, market, loss-line counts, the review-candidate list and an Excel decision workbook.  
**Out of scope:** actual discount changes, estimated savings, supplier negotiation, customer demand elasticity and company-wide price optimisation. These require more data and approval.

## Requirements
| ID | Priority | Requirement and acceptance criterion | Evidence |
|---|---|---|---|
| BR-01 | Must | Compare sales and profit for the full 2011–2014 dataset. Totals reconcile to the original workbook within 0.01 source units. | Overview, Checks |
| BR-02 | Must | Group records into original discount bands without overlaps: 0%, >0–20%, >20–50%, >50%. Show total sales, profit and weighted margin. | Discount Review |
| BR-03 | Must | Show product and market profitability separately, using the same source scope. | Product Review, Market Review |
| BR-04 | Must | Mark a group as “Review loss” when total profit is negative. Provide a detailed combination list sorted lowest profit first. | Review tabs, review_candidates.csv |
| BR-05 | Must | Provide traceable metrics and data-validation evidence; distinguish lines from distinct orders. | Checks, source_checks.json |
| BR-06 | Should | Define decision owners, investigation steps and a way to monitor a future pilot. | Process and recommendations |
| BR-07 | Should | Retain source dashboard and separate additional analysis so existing slicers and pivots remain intact. | dashboard/ |

## User stories
- **US-01 — Pricing manager:** As a pricing manager, I want to see sales and actual profit by discount band, so I can identify where a discount policy needs review. Acceptance: four source bands, grouped metrics and negative-profit highlights.
- **US-02 — Category manager:** As a category manager, I want to find loss-making sub-categories and market combinations, so I can investigate before changing prices. Acceptance: margin, profit, loss-line count and review status for each group.
- **US-03 — Finance analyst:** As a finance analyst, I want separate source controls and clear formulas, so I can reconcile outputs before the report is used. Acceptance: sales, profit and line counts match independent controls; undefined rates are not forced to zero.

## Success criteria for a future pilot
Agree a baseline, decision horizon, comparison group and targets with the proposed business owners before rollout. Compare profit, total sales, margin, order volume and customer retention where available. A profit increase with severe volume deterioration is not automatically success. No numeric improvement target is asserted from this dataset alone.
