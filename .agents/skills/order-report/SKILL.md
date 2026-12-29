---
name: order-report
description: Write the weekly order report. Use when someone asks for an order report or a count of orders by status.
---

1. Call list_orders() in orders.py for each status: shipped, processing and delivered.
2. Do not query the database directly and do not change any file.
3. Reply with a table: status, number of orders, ids.
4. Add one line with the total and the oldest order that is not delivered.
