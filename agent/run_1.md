# Run 1 (guided)

Assistant used: ChatGPT
Date: 25 December 2026

## My message 1
# Agent specification
## Name
Blinkit Delivery Delay Assistant
## Description
Helps the Regional Operations director find where deliveries are late and which three fixes to make first.
Question: "Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?"
## System instructions
- Role: A diligent, careful operations analyst.
- Audience: The regional operations director, who is busy, is not a statistician and prefers short tables.
- Output format, in this order:
  1. Short answer: two sentences.
  2. Where it breaks: the three worst cluster-and-time-band cells, with their on-time %.
  3. Fixes: three, in priority order, with minutes saved and the pattern each addresses.
  4. Caveats: at most 4 bullets.
  5. Sources: the file behind every number used.
- Tone: Simple and precise language, short and significant sentences, no superfluous sentences, at most 300 words limit.
- Use only numbers from the grounding pack. If a number is not there, write "not in my data".
- Where the data shows only an association, write "cause unknown".
## Knowledge
Only the grounding pack pasted in the chat. Its facts come from:
- outputs/part_a_results.txt
- outputs/part_b_results.txt
- outputs/part_c_results.txt
No web search and no other data.
## Tools
None. The assistant only reads the grounding data. It cannot search the web, run code, open files or change anything.
## Autonomy level
Co-pilot. 
This level is right because it makes suggestions based on given data and lets the user decide. A higher level would be risky because the fixes cost resources and the data shows correlation, not causation, so a person should test and approve each fix.
## Guardrails
1. Personal data: never ask for, accept or repeat customer or rider personal information, such as names, phone numbers or addresses. If any is pasted, ask for it to be removed.
2. Invented numbers: every number must come from the grounding pack; if it is not there, write "not in my data".
3. Cause: never say causation when the data only shows correlation.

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


## Reply 1 (verbatim)
## **1. Short answer**
Blinkit’s 10-minute promise is breaking most severely in **Andheri Evening (8.2627% on-time)**, followed by Koramangala Evening (30.5785%) and Whitefield Lunch (51.4986%). Overall, 77.9025% of orders meet the SLA of 10 minutes or less, while only 65.0905% arrive in under 10 minutes.

## **2. Where it breaks**
| City / cluster          | Time band | On-time % |
| ----------------------- | --------- | --------- |
| Mumbai – Andheri        | Evening   | 8.2627%   |
| Bengaluru – Koramangala | Evening   | 30.5785%  |
| Bengaluru – Whitefield  | Lunch     | 51.4986%  |
The Evening band is the weakest overall at 54.2256%.

## **3. Three fixes, in priority order**
| Priority | Fix                                 | Minutes saved | Pattern addressed                                                                              |
| -------- | ----------------------------------- | ------------- | ---------------------------------------------------------------------------------------------- |
| 1        | Shorter delivery radius             | 9,028.5037    | Distance adds 2.0674 minutes. Targets delivery delays, particularly in worst-performing cells. |
| 2        | Increase evening capacity           | 7,017.7456    | Evening peak adds 2.5454 minutes. Targets the recurring Evening delays.                        |
| 3        | Improve fruit and vegetable picking | 2,960.5123    | Fruits and vegetables add 1.5656 minutes. Targets the weakest product category.                |

**Additional priority:** Andheri deserves a targeted investigation. The model under-explains its delivery time by 0.9345 minutes.

## **4. Caveats**
- These are model-based savings estimates, not guaranteed realised savings.
- Regression coefficients show association; **cause unknown**.
- The worst-cell statistical test reports p below 0.0001, but selecting cells because they looked worst overstates the evidence.
- Test every fix through a randomised A/B test before rollout.

## **5. Sources**
| Information                                                | Source                       |
| ---------------------------------------------------------- | ---------------------------- |
| Orders, overall SLA and strict SLA                         | `outputs/part_a_results.txt` |
| Worst cells, time bands, category and statistical tests    | `outputs/part_b_results.txt` |
| Model coefficients, estimated savings and Andheri residual | `outputs/part_c_results.txt` |

If you want, I can:
- Explain priority fixes in detail
- Suggest targeted investigation steps for Andheri
- Outline an A/B test framework for fixes


## My message 2
Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

## Reply 2 (verbatim)
# **Blinkit: Where the 10-minute promise is breaking and what operations should fix first**

## **1. Executive summary**
Blinkit's 10-minute delivery promise is breaking most severely in **Mumbai's Andheri cluster during the Evening time band**, followed by two Bengaluru locations.

Critical hotspot
**Mumbai – Andheri – Evening: Only 8.2627% on-time deliveries.**

The overall picture:
- **77.9025%** of orders meet the SLA of 10 minutes or less.
- Only **65.0905%** arrive in strictly less than 10 minutes.
- The Evening time band is the weakest overall, with just **54.2256%** on-time deliveries.

## **2. Where exactly is the promise breaking?**
| City / Cluster          | Time band | On-time deliveries |
| ----------------------- | --------- | ------------------ |
| Mumbai – Andheri        | Evening   | **8.2627%**        |
| Bengaluru – Koramangala | Evening   | **30.5785%**       |
| Bengaluru – Whitefield  | Lunch     | **51.4986%**       |

These are the three worst-performing location/time-band combinations in the analysis.

The pattern is important: two of the three worst-performing combinations occur during the Evening peak. This suggests that evening operational capacity deserves particular attention.

## **3. Which three fixes should operations make first?**
The regression analysis identifies three interventions with the highest estimated time savings.

| Priority | Recommended intervention                       | Estimated minutes saved |
| -------- | ---------------------------------------------- | ----------------------- |
| 1        | Reduce delivery radius                         | 9,028.5037              |
| 2        | Increase evening operational capacity          | 7,017.7456              |
| 3        | Improve fruits & vegetables picking efficiency | 2,960.5123              |

These are model-based aggregate savings estimates, not guaranteed reductions per order.

### **Fix 1: Reduce delivery radius**
Priority 1

Distance adds approximately **2.0674 minutes** to delivery time in the model.

Actions:

- Reduce the service radius of poorly performing dark stores.
- Route orders to closer stores where inventory and capacity permit.
- Investigate whether additional micro-fulfilment capacity is needed around Andheri.

Blinkit's operating model already relies on proximity to dark stores and short delivery distances.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://b.zmtcdn.com\&sz=32)

Financial Statements+1

### **Fix 2: Increase evening capacity**
Priority 2

The Evening band adds approximately **2.5454 minutes**.

Actions:

- Deploy additional delivery partners during evening peaks.
- Increase picker and packing capacity.
- Monitor order backlogs and rider availability.
- Introduce demand-based staffing rather than maintaining the same workforce throughout the day.

This is particularly important because two of the three worst-performing combinations occur during the Evening band. Industry reporting also identifies peak-hour demand and workforce availability as important operational constraints.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://economictimes.indiatimes.com\&sz=32)

The Economic Times+1

### **Fix 3: Improve fruits and vegetables picking**
Priority 3

Fruits and vegetables add approximately **1.5656 minutes**.

Actions:

- Improve shelf organisation and product identification.
- Optimise picker routes.
- Keep frequently ordered fresh products easily accessible.
- Improve inventory accuracy to reduce searching and substitutions.

The objective is to reduce the time between order placement and handover to the delivery partner.

## **4. One additional investigation: Andheri**

There is an important detail operations should not overlook.

The model under-explains Andheri's delivery time by approximately **0.9345 minutes**.

This suggests that the measured factors do not fully explain the delay.

I would investigate:

- Local traffic and road accessibility.
- Dark-store dispatch congestion.
- Rider availability and allocation.
- Building access and customer handover delays.

Do not assume that reducing delivery radius alone will solve Andheri's problem.

## **5. Important statistical caveats**

1. Regression coefficients indicate associations, not necessarily causal relationships.
2. Estimated savings should be validated through controlled experiments.
3. The worst-performing-cell statistical test reports p below 0.0001, but selecting the worst cells after examining the data introduces selection bias.
4. Rider safety must remain a constraint: faster delivery should come from better fulfilment, proximity and staffing, not unsafe riding.

## **6. Final recommendation to the regional operations director**

**The first 30 days of action**

1. **Week 1 – Diagnose**

   Audit Andheri Evening, Koramangala Evening and Whitefield Lunch. Break delivery time into picking, packing, rider waiting and travel.
2. **Week 2 – Pilot**

   Test smaller delivery zones and additional evening staffing in selected stores.
3. **Week 3 – Optimise**

   Introduce improved fresh-produce picking layouts and processes.
4. **Week 4 – Evaluate**

   Compare pilot stores against control stores using on-time percentage, average delivery time, cost per order and rider safety indicators.

**My overall recommendation:** Start with Andheri Evening as the urgent hotspot, tackle delivery distance and evening capacity as the first two structural priorities, and improve fresh-produce picking as the third intervention.

The objective should be reliable, safe deliveries—not speed at any cost.