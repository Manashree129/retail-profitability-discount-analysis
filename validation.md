# Data validation and acceptance testing

## Data source and grain
Use the `superstore` sheet in the supplied Global Superstore workbook, not the drill-through `Detail1` sheet (which is a subset). One row is an order line. An Order ID can appear on multiple lines; total orders and customers require distinct counts. Source period: 1 Jan 2011–31 Dec 2014.

| Metric | Definition |
|---|---|
| Sales / profit | Sum of source Sales / Profit |
| Profit margin | Sum of profit divided by sum of sales |
| Loss lines | Count of rows where Profit < 0 |
| Avg. line discount | Sum of row discount fractions divided by line count |
| Discount band | 0% no discount; >0% to 20% low; >20% to 50% medium; >50% high |
| Review status | Negative total profit = Review loss; otherwise Monitor |

## Executed data checks
| Check | Result |
|---|---|
| Source rows | 51,290 |
| Unique Row.ID | 51,290 |
| Distinct Order.ID | 25,035 |
| Distinct Customer.ID | 4,873 |
| Required numeric fields | No missing Sales, Profit or Discount |
| Discount bands | Recomputed bands match all source labels |
| Negative delivery days | 0 |
| Zero-sales lines | 1; kept in totals, individual margin undefined |
| Aggregated source combinations | 322; totals reconcile |
| Control sales | 12,642,905.00 |
| Control profit | 1,467,457.29 |

## Requirements traceability and acceptance tests
The source checks and Excel formula results were independently checked. Business user acceptance and pilot decisions remain proposed; there is no actual company sign-off.

| Test | Requirement | Expected result | Evidence / status |
|---|---|---|---|
| T01 | BR-01, BR-05 | Sales, profit and line-count differences equal zero | Checks tab; validated |
| T02 | BR-02 | 20% is Low, 50% is Medium, and above 50% is High; all source rows map correctly | validate_analysis.py; validated |
| T03 | BR-03 | Every product and market group reconciles to source totals | Review tabs and CSVs; validated |
| T04 | BR-04 | Medium, High and Tables show Review loss; positive groups show Monitor | Review tabs; validated |
| T05 | BR-04 | Combination list sorted by total profit from lowest first | review_candidates.csv; validated |
| T06 | BR-06 | Business owners agree pilot scope and success criteria | Proposed, not executed |
| T07 | BR-07 | Original workbook remains unchanged; additional workbook is separate | Files retained; native Excel interaction requires desktop verification |

## Refresh
Run `python analysis/validate_analysis.py` to regenerate CSVs and source controls. The companion workbook contains the original 322-group aggregated snapshot, not a live link to the large Excel file. For the same structure, paste source_summary.csv values into Source Summary starting B8, update independent controls and distinct counts, and verify the Checks tab. If new groups or dimensions are added, extend the formula ranges and review label sets before using the results. Preserve the original workbook when updating.
