---
name: schema-exploration
description: Use FIRST when the user asks an analytical question and you have not yet inspected the relevant tables.
---

# Schema Exploration Skill

## Procedure
1. Run: `sqlite3 business.db ".tables"` to list all tables.
2. For each candidate table: `sqlite3 business.db ".schema <table>"`.
3. Identify primary keys and likely foreign keys (id columns).
4. Sketch the join graph mentally before writing SQL.
5. Hand off to query writing.

## Schema cheat sheet (this DB)
- customers <- orders -> order_items -> products
- orders.customer_id   = customers.customer_id
- order_items.order_id = orders.order_id
- order_items.product_id = products.product_id
- Revenue = SUM(products.unit_price * order_items.quantity)