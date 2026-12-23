# Part B findings

## (a) Three bottleneck patterns
The three bottlenecks are Andheri Evening (8.2627%), Koramangala Evening (30.5785%) and Whitefield Lunch (51.4986%).
The fourth-lowest cell is Powai Evening at 70.1717%, which is 18.6731 percentage points higher than the third bottleneck (70.1717 − 51.4986 = 18.6731).

## (b) Lowest band, category and cluster
The lowest band is Evening (54.2256%), the lowest category is Fruits & Vegetables (62.8239%) and the lowest cluster is Andheri (64.9351%).
A cluster average alone would hide this because it mixes the late evening orders with the on-time orders from other times, so Andheri's overall figure (64.9351%) looks much better than its evening figure (8.2627%).

## (c) Boundary note
on_time_pct is 77.9025% but on_time_pct_strict is 65.0905%, a gap of 12.8120 percentage points (77.9025 − 65.0905 = 12.8120). This gap comes from orders that took exactly 10 minutes. The rule must be written down, otherwise two people could report different on-time rates from the same data.

## (d) Test 1
H0: orders outside the bottlenecks take, on average, at least as long as orders inside them.
H1: orders outside the bottlenecks are faster on average.
Alpha is 0.05. The p-value is less than 0.0001, so I reject H0.
A Type I error would mean believing the bottleneck orders are slower when they are not, so Blinkit would waste resources fixing them.
The p-value overstates the evidence because the three cells were chosen for looking slow, so this is not a fair test.

## (e) Test 2
H0: Thane orders take, on average, at least as long as Powai orders.
H1: Thane orders are faster on average. Alpha is 0.05.
The p-value is 0.2697, which is greater than 0.05, so I do not reject H0.
This does not prove Thane and Powai are equal. It only means the data did not show enough evidence of a difference.
A Type II error would mean Thane is actually faster than Powai but we miss it, so Blinkit might not act on the slower deliveries in Powai.

## (f) Where versus why
A cell-level pattern shows where the promise breaks but not why, because it shows correlation, not causation.
One possible lurking variable is traffic, because heavier traffic in the evening could make riders slower, and the bottleneck table does not measure it.