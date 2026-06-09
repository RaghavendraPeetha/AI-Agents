---
name: business-answer-formatting
description: Use when producing the final answer to an analytical question for a business stakeholder.
---

# Business Answer Formatting Skill

## Output template
1. **Direct answer** — one or two sentences, plain English, with the number.
2. **How we got it** — one sentence on the join/aggregate logic.
3. **Caveats** — nulls, time window, currency, sample size.
4. **Suggested follow-ups** — 2-3 questions a stakeholder might ask next.

## Style
- Round numbers to a sensible business unit ($12.3K not $12345.67).
- Never quote the SQL in the direct answer; quote it under "How we got it".
- Always end with: `Skill usage: <which skills you consulted>` and
  `Assumptions: <any assumptions made>`.

## Example output

```
Home & Kitchen generated the most revenue, at about $100.2K, ahead of
Electronics at $78.5K.

How we got it: joined order_items to products on product_id, summed
quantity * unit_price grouped by category, ordered descending.

Caveats: revenue is computed from product unit_price at the time of
order; the dataset covers ~2 years; nulls excluded.

Skill usage: schema-exploration, sql-safety, business-answer-formatting
Assumptions: revenue = sum(quantity * unit_price); historical pricing not modeled.
```