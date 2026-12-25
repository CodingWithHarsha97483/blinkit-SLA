# Grounding pack

## Grounding data (treat as true)
| # | Fact | Value | Source file |
|---|------|-------|-------------|
| 1 | Clean orders analysed | 8734 | outputs/part_a_results.txt |
| 2 | On-time rate (10 minutes or less) | 77.9025% | outputs/part_a_results.txt |
| 3 | Strict on-time rate (under 10 minutes) | 65.0905% | outputs/part_a_results.txt |
| 4 | Three worst cells | Andheri Evening 8.2627%; Koramangala Evening 30.5785%; Whitefield Lunch 51.4986% | outputs/part_b_results.txt |
| 5 | Fourth-worst cell | Powai Evening 70.1717% | outputs/part_b_results.txt |
| 6 | Worst band, category, cluster | Evening 54.2256%; Fruits & Vegetables 62.8239%; Andheri 64.9351% | outputs/part_b_results.txt |
| 7 | Test 1: other orders vs worst cells | means 8.1374 vs 12.0907 min, p = 0.0000 (below 0.0001), reject H0: yes | outputs/part_b_results.txt |
| 8 | Test 2: Thane vs Powai | means 8.2602 vs 8.3104 min, p = 0.2697, reject H0: no | outputs/part_b_results.txt |
| 9 | Final model | n = 8734, R² = 0.6790; minutes added: distance_km 2.0674, evening_peak 2.5454, fruits_veg 1.5656, items 0.3472 | outputs/part_c_results.txt |
| 10 | Fixes ranked by minutes saved | 1. shorter radius 9028.5037; 2. evening capacity 7017.7456; 3. fruit and veg picking 2960.5123 | outputs/part_c_results.txt |
| 11 | Cluster the model under-explains | Andheri, 0.9345 min | outputs/part_c_results.txt |

## Decision guidelines
The SLA is "delivered in 10 minutes or less". Always report the strict
rate (under 10) next to it.
2. A difference counts as real only when the Welch test gives p < 0.05, and
the worst cells' p-value overstates the evidence because they were picked
for looking worst.
3. Rank fixes by minutes saved, then check where the promise actually
breaks. A fix that targets the worst cells may go first even if its total
is smaller; say so and explain why.
4. Never recommend on one number alone. Each fix needs its minutes saved,
the pattern it addresses and its caveat.
5. A regression coefficient shows association, not cause. Every fix is
tested with a randomised A/B test before rollout.