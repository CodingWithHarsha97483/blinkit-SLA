# Chart specification

## Chart 1: Where does the promise break?
- Question it answers: Which cluster and time-band have the fewest on-time deliveries?
- Chart type and why: Bar chart, because we are comparing different cells.
- X axis: Cell (cluster name and time band)
- Y axis: On-time rate (unit: %)
- Baseline: Starts at zero, so that the differences between bars are not overstated.
- Colour: Saturation based. The three worst cells are dark blue and the other cells are light blue. This is colour-blind friendly, and there is no rainbow.

| Cluster | Time band | On-time % |
|---------|-----------|-----------|
| Andheri | Evening | 8.2627 |
| Koramangala | Evening | 30.5785 |
| Whitefield | Lunch | 51.4986 |
| Powai | Evening | 70.1717 |
| HSR Layout | Lunch | 85.0275 |
| Thane | Afternoon | 85.0932 |

Worst 6 of 24 cells; full table in outputs/part_b_cell_table.csv.

## Chart 2: When does the promise break?
- Question it answers: Which time-band has the lowest on-time rate?
- Chart type and why: bar chart, because we are comparing time bands.
- X axis: time-bands
- Y axis: On-time rate (unit: %)
- Baseline: Starts at zero, so that differences are not overstated.
- Colour: Saturation based; The worst band is deep-blue and the others are light-blue.

| Time band | On-time % |
|-----------|-----------|
| Evening | 54.2256 |
| Lunch | 84.6391 |
| Morning | 91.2226 |
| afternoon | 91.5690 |

## Chart 3: Which fix saves the most minutes?
- Question it answers: Which fix saves the most minutes?
- Chart type and why: Bar chart, because we are comparing fixes.
- X axis: Fixes
- Y axis: Minutes saved over four weeks (unit: minutes)
- Baseline: Starts at zero, so that differences are not overstated.
- Colour: Saturation based. Evening rider capacity, my first recommendation, is dark blue and the others are light blue.

| Fix | Minutes saved |
|---|---|
| Shorter radius (0.5 km) | 9028.5037 |
| Evening rider capacity | 7017.7456 |
| Fruit and veg picking | 2960.5123 |

Note: my recommended order differs (evening riders first), because a shorter radius may need new stores.

## Dashboard
The three charts use a tiled layout to avoid overlapping charts. Chart 1 acts as a filter: clicking a cell bar updates Chart 2. The reader also gets a city and category filter.

Chart 3 is not filtered, because its values are totals for all orders.
