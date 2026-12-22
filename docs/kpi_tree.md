# KPI tree

## North Star
On-time delivery rate (on_time_pct): 77.9025%
Owner: Regional operations director

## Influencing metrics
| Metric | Formula | Value | Owner | How it moves the North Star |
|--------|---------|-------|-------|-----------------------------|

| Evening-peak share | evening_peak_orders / rows_clean | 2757 / 8734 = 31.57% |Logistics head|When more orders are placed in the evening, there may not be enough delivery agents, so fewer orders are delivered on time| 

| Fruits and veg share | fruits_veg_orders / rows_clean | 1891 / 8734 = 21.65% |Dark store manager|When more orders contain fruits and vegetables, picking and packing may take longer, so fewer orders are delivered on time|

| Mean delivery time | mean_delivery_min | 8.7362 min |City Operations head|When the average delivery time goes up, more orders are delivered late, so the on-time rate decreases|

| Daily order volume | rows_clean / distinct_order_dates | 8734 / 28 = 311.93 |Logistics head|When daily orders increase without more delivery agents, orders may take longer to be delivered, so fewer orders are delivered on time|

## Guardrails
| Metric | Value | Owner | How pushing the North Star could harm it |
|--------|-------|-------|------------------------------------------|

| on_time_pct_strict | 65.0905% |City Operations head|If teams only aim to deliver within 10 minutes, more orders may take exactly 10 minutes, so the strict on-time number decreases, even if the on-time rate looks good|

| median_delivery_min | 9.0000 min |city Operations head|If teams focus only on orders close to 10 minutes, other orders may become delayed, so the median delivery time increases|

| Blank share | 266 / 9000 = 2.96% |Dark store manager|If teams are under pressure to improve the on-time rate, late orders may be left blank, so the blank share increases and the on-time rate looks better than it really is|

## Type of analysis
This KPI tree is descriptive because it shows what happened; Part C adds a predictive view by estimating what drives delivery time, and a prescriptive view by ranking which fixes to make first.