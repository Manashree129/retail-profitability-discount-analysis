# Decision process and business recommendations

The following diagrams are **proposed case-study workflows**. The AS-IS flow represents a sales-led reporting approach, not an observed company process.

## AS-IS: sales-led review
```mermaid
flowchart LR
 A[Sales records] --> B[Total sales and sales ranking]
 B --> C[Discuss top products and markets]
 C --> D[Profitability questions require separate review]
```

## TO-BE: profitability-led promotion review
```mermaid
flowchart TD
 A[Collect sales profit and discount data] --> B[Validate totals and discount bands]
 B --> C[Show sales profit margin and loss groups]
 C --> D{Negative total profit?}
 D -->|Yes| E[Pricing and category review]
 D -->|No| F[Monitor performance]
 E --> G[Check cost mix and prior promotion context]
 G --> H[Agree limited test and success measures]
 H --> I[Compare results and decide whether to expand]
 I --> F
```

## Evidence-to-action matrix
| Finding | Proposed action | Additional evidence needed | Owner (proposed) | Success measure |
|---|---|---|---|---|
| Medium and high discount groups have losses of 402,100 and 412,582 | Review product/market combinations in candidate list; test a narrower promotion policy where appropriate | Product cost, selling price, campaign goal, demand | Pricing manager | Profit and margin vs comparable baseline; sales volume maintained within agreed tolerance |
| Tables loss 64,083 despite sales 757,034 | Review tables by market and discount band; investigate pricing and costs | SKU cost and shipping-cost accounting | Category manager | Sub-category total profit and margin |
| EMEA margin 5.45%, lowest of seven markets | Compare mix and discount patterns with profitable markets | Market-specific costs, product mix and currency definitions | Regional manager | Margin, profit and sales volume |

## Business rules
- Profit = sum of source Profit, not sales minus a separately inferred cost.
- A group is flagged when aggregate profit is below zero. A flagged line or group is a review candidate, not a decision to stop selling it.
- Weighted margin = total profit / total sales. Do not average percentages from individual records.
- Discount-band cutoffs match the original workbook.
- Average discount is the unweighted mean across order lines; it is not a revenue-weighted discount.
- Compare groups over the same period. A group with no sales has undefined margin.

## Decision follow-through
Review the candidate list with pricing and finance. Select a limited test only when cost and demand information is available. Compare against a similar group and baseline, and record the decision. No promotion was implemented or experimentally tested in this portfolio project.
