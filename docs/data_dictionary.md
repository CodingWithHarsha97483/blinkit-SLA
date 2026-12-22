# Data dictionary

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|-------|--------|---------|------------------------|-------------|-------------------|

| orders_raw.csv | order_id | Number that identifies each order | Integer, 1 to 9000 | Tech team | 60 duplicate rows repeated an order_id, they were removed during cleaning |

| orders_raw.csv | store_id | Number identifying the store | Integer, 1 to 12 | City operations manager | A wrong store ID could count the order under the wrong store or cluster and distort their on-time rates |

| orders_raw.csv | cluster | Zone where the store is located | Names of 6 local areas | City operations manager | The same area was spelled in different ways, 17 spellings in total |

| orders_raw.csv | city | City where the order was served | Mumbai or Bengaluru | City operations manager | Comparing only the cities may hide problems in particular local areas |

| orders_raw.csv | category | Type of product in the order | 5 product categories | Category manager | The same category was spelled in different ways, 10 spellings in total |

| orders_raw.csv | order_ts | Date and time when the order was placed | Date and time, YYYY-MM-DD HH:MM:SS | Tech team | It does not show when the order was delivered, or how long each step such as packing took |

| orders_raw.csv | items | Number of items in the order | Integer, 1 or more | Dark store manager | The count does not show item size or weight, so packing effort can differ between orders with the same number |

| orders_raw.csv | distance_km | Distance from the dark store to the delivery point | Kilometres, decimal number | Logistics head | 42 distances were impossible (over 10 km) and were replaced with the median |

| orders_raw.csv | riders_per_open_order | Number of riders online for each waiting order | Decimal number, 0.2 or more | Logistics head | A low value may delay more orders; it also falls in the evening, so its effect is hard to separate from the evening rush |

| orders_raw.csv | delivery_min | Minutes from order placed to delivered | Whole number of minutes | City operations manager | 266 delivery times were blank (rows dropped) and 23 were impossible, over 90 minutes (replaced with the median) |