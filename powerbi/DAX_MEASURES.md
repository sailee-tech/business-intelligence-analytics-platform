# DAX Measures

```DAX
Total Revenue = SUM(fact_sales[revenue])
Total Cost = SUM(fact_sales[total_cost])
Gross Profit = [Total Revenue] - [Total Cost]
Profit Margin % = DIVIDE([Gross Profit], [Total Revenue], 0)
Total Orders = DISTINCTCOUNT(fact_sales[order_id])
Units Sold = SUM(fact_sales[quantity])
Average Order Value = DIVIDE([Total Revenue], [Total Orders], 0)
```
Format monetary measures as currency and Profit Margin % as percentage.
