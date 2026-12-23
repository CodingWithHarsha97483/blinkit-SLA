# Blinkit Delivery SLA Diagnostic

## Run order
Run from the repository root:
1. python generate_data.py
2. python code/part_a.py
3. python code/part_b.py
4. python code/part_c.py

## Fingerprint
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229

## Why each cleaning rule is reasonable
1. Duplicates are dropped because counting an order twice would distort the on-time rate.
2. Defects are counted before fixing to keep a record of how trustworthy the data was.
3. Spellings are standardised so that the same area or category is not treated as different ones.
4. Impossible values are replaced with the median because it is not affected much by very large values.
5. Blank delivery times are dropped, not filled, because the real time is unknown and filling it would be made-up data.
6. New columns are added to group orders by time of day and check which were on time.

The medians (delivery 9.0000 min, distance 1.8000 km) were calculated before any value was replaced.

## AI help
An AI assistant helped write code/part_a.py, code/part_b.py and code/part_c.py.