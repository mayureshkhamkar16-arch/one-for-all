---
name: inventory-demand-planning
description: Forecasts demand and sets reorder points, safety stock and order quantities per SKU so stock-outs and excess inventory both stay low.
category: operations
triggers: [demand forecast, reorder point, safety stock, stock out, overstock, inventory planning, purchase order quantity, sku forecast]
agents: [backend-data-master, ecommerce-master]
---
# Inventory and Demand Planning

Each SKU has a forecast, a reorder point and a safety stock based on data, and buyers get a weekly list of what to order and how much.

## When to use
- Frequent stock-outs on fast movers while slow movers pile up.
- Purchasing is done by gut feel or last order quantity.
- Lead times from suppliers changed.
- Planning for a seasonal peak or promotion.

## Steps
1. Clean history: daily or weekly units sold per SKU per location for 12 to 24 months. Mark stock-out periods, because zero sales while out of stock is not zero demand.
2. Segment SKUs with ABC (by revenue: A top 80 percent, B next 15, C last 5) and XYZ (by demand variability). Spend planning effort on A and on volatile items.
3. Forecast with simple methods first: moving average or exponential smoothing for stable items, seasonal models where yearly patterns exist. Measure error with MAPE or weighted MAPE on a holdout.
4. Get supplier lead time and its variability from receipts, not from quotes.
5. Compute safety stock and reorder point per SKU:

```text
safety_stock  = z * sqrt(LT * sigma_d^2 + d_avg^2 * sigma_LT^2)
reorder_point = d_avg * LT + safety_stock
# z ~ 1.65 for about 95 percent cycle service level; d in units per day, LT in days
```

6. Choose order quantity: economic order quantity as a baseline, then round to supplier pack size and minimum order quantity.
7. Generate a weekly buy list: SKUs where on hand + on order - committed <= reorder point, with suggested quantity.
8. Overlay known events (promotions, launches, holidays) as manual adjustments with a note and owner.
9. Review monthly: forecast error by segment, fill rate, stock-out days, weeks of cover, aged stock over 180 days.

## Checks (done when)
- History excludes or adjusts stock-out periods.
- Every active A and B SKU has a reorder point and safety stock.
- Forecast error is measured on a holdout and reported by segment.
- The buy list reconciles with on hand, on order and committed quantities.
- Aged stock report exists with an action per line (markdown, bundle, return to vendor).

## Pitfalls
- Forecasting from sales that were capped by stock-outs, which locks in shortages.
- One service level for all SKUs; C items rarely deserve 99 percent.
- Ignoring lead time variability, which often matters more than demand variability.
- Letting promotions pollute the baseline; tag them and remove from history.
- Unit mismatches (cases vs eaches) between supplier and store systems.
