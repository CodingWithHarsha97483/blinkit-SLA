# Verification log

## Claims from the guided reply (Reply 2)
| # | Claim | Checked against (file and value) | Verdict |
|---|-------|----------------------------------|---------|
| 1 | Andheri Evening has 8.2627% on-time deliveries | outputs/part_b_results.txt, bottleneck_1_on_time_pct = 8.2627 | supported |
| 2 | The Evening band has 54.2256% on-time deliveries | outputs/part_b_results.txt, lowest_band_on_time_pct = 54.2256 | supported |
| 3 | Reducing the delivery radius saves 9028.5037 minutes | outputs/part_c_results.txt, fix_rank_1_minutes_saved = 9028.5037 (for a 0.5 km shorter distance, over four weeks) | supported |
| 4 | Distance adds about 2.0674 minutes to delivery time | outputs/part_c_results.txt, coef_distance_km = 2.0674 (minutes per km; the claim leaves out "per km") | supported |
| 5 | Blinkit's operating model relies on proximity to dark stores | agent/grounding_pack.md, no such fact found | unsupported |

## Defects found
1. In the guided reply, ChatGPT added proximity to dark stores that is not in my grounding pack, although I told it to use only grounding data.
2. In the baseline reply, ChatGPT gave Mumbai 73.1% and Bengaluru 73.7% on time. This is a problem because these numbers come from an outside web report and are not in my project data.
3. The AI ssistant was given a 300 words limit, but it surpassed the limit.

## Baseline versus guided
1. The baseline reply used web-based data.
2. With the grounding pack, the guided reply used mainly my project data and named the three worst cluster-and-time-band cells.
3. However, the grounding pack did not stop ChatGPT from exceeding the 300-word limit.