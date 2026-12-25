# Baseline run

Assistant used: ChatGPT (free), 25 December 2026

## My message
Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

## Reply (verbatim)
# **Blinkit: Where the 10-minute delivery promise breaks in Mumbai and Bengaluru**

**My central diagnosis:** Blinkit's biggest challenge is not simply the distance between a dark store and a customer. It is the coordination of three things: store fulfilment, rider availability and last-mile delivery.

A delivery can be delayed even when the customer lives close to a dark store. If picking takes too long, a rider is unavailable, or an order is batched with another delivery, proximity alone cannot save the ETA.

One important distinction: the 10-minute claim is not a reliable universal service benchmark. Blinkit and other quick-commerce platforms removed explicit 10-minute delivery branding in January 2026 following government intervention. The operational objective should therefore be **reliable, safe and accurately estimated delivery**, rather than forcing every order into a 10-minute window.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://economictimes.indiatimes.com\&sz=32)

The Economic Times+2



## **1. Where is the problem concentrated?**

The available diagnostic reports the following city-level on-time delivery (OTD) performance:

**City-level on-time delivery**

**Mumbai**

# **73.1%**

**Bengaluru**

# **73.7%**

Both cities are below the reported Pune benchmark of 80.8%. Mumbai trails Bengaluru by 0.6 percentage points.

The important finding is that this is not exclusively a Mumbai problem or a Bengaluru problem. Both cities exhibit fulfilment and dispatch bottlenecks.

### **The three biggest sources of delay**

| Operational stage | On-time orders | Late orders | Additional delay |
| ----------------- | -------------- | ----------- | ---------------- |
| Picking           | 3.10 min       | 5.08 min    | +1.98 min        |
| Rider waiting     | 2.98 min       | 5.42 min    | +2.44 min        |
| Travel            | 4.1 min\*      | 6.6 min\*   | +2.5 min         |

*Travel figures are approximate, derived from the reported additional delay.*

Late orders take an average of 16.5 minutes compared with 9.6 minutes for on-time orders.

This is particularly revealing: **the problem starts inside the dark store, continues at dispatch and gets amplified on the road.**

Source: three-page operational diagnostic, [Blinkit Central Operations report](https://www.scribd.com/document/1105006030/1796676142429-pdf?utm_source=chatgpt.com). Its underlying dataset and methodology are not independently verifiable, so treat these figures as diagnostic findings rather than audited company-wide statistics.

## **2. Which three fixes should operations make first?**

Here is my recommended priority order.

1

**Introduce dynamic ETA prediction**

PRIORITY: HIGHEST

The reported ETA model has weak correlation with actual delivery distance (r = 0.33) and a negative relationship with peak-hour conditions (r = -0.27).

**What to do:**

- Replace a relatively flat 10-minute estimate with dynamic ETAs.
- Incorporate distance, traffic, rainfall and store workload.
- Update ETAs when conditions change.

**Expected benefit:** Fewer unrealistic promises, better customer expectations and potentially a 5–8 percentage-point improvement in OTD, as estimated in the diagnostic.

2

**Fix evening rider shortages (7–10 PM)**

PRIORITY: HIGH

Peak-hour OTD reportedly falls from 76% to 71%.

Rider waiting time increases from 3.39 to 4.41 minutes.

**What to do:**

- Forecast demand by dark store and hour.
- Introduce targeted peak-hour rider incentives.
- Monitor active rider availability and order acceptance rates.
- Maintain an appropriate rider buffer during evening surges.

**Expected benefit:** Reduced dispatch waiting, fewer rider-unavailable cancellations and more predictable delivery performance.

3

**Synchronise picking and rider dispatch**

PRIORITY: HIGH

Late orders reportedly experience 5.08 minutes of picking and 5.42 minutes of rider waiting.

**What to do:**

- Assign riders closer to the expected packing-completion time.
- Trigger rider dispatch when picking is nearly complete.
- Improve picker allocation during demand surges.
- Track picker productivity and order handover delays.

**Expected benefit:** Less rider idle time, smoother store handovers and faster order completion.

## **3. Additional issue: customer dissatisfaction**

There is another important finding that operations should not ignore.

Orders delayed by more than five minutes reportedly generate:

| Customer impact  | More than 5 min late | Never late |
| ---------------- | -------------------- | ---------- |
| Support tickets  | 1.75                 | 1.48       |
| Goodwill credits | ₹61.40               | ₹34.80     |

This suggests that delays have a disproportionate customer-service cost.

I would introduce an automated intervention system:

- Detect orders likely to exceed their promised ETA by five minutes.
- Notify customers proactively.
- Provide tiered goodwill credits when justified.
- Identify repeatedly underperforming dark stores.

## **4. How should the operations director measure success?**

I would establish this scorecard:

| KPI                       | Current baseline | Target                      |
| ------------------------- | ---------------- | --------------------------- |
| All-order OTD             | 73.7%            | 85%+                        |
| Average delivery duration | 11.3 min         | Below 10 min where feasible |
| Picking time              | 3.6 min          | Below 3 min                 |
| Rider waiting time        | 3.6 min          | Below 2 min                 |
| Peak-hour OTD             | 71%              | 80%+                        |
| Ops-fault cancellations   | 26 reported      | Reduce by 50%               |

These targets are proposed operating goals, not verified forecasts. The OTD measure should count operationally caused cancellations as failures, rather than excluding them and artificially inflating performance.

## **5. Final recommendation to the regional operations director**

If I had to communicate the entire diagnosis in a single executive summary:

**Blinkit's delivery problem in Mumbai and Bengaluru is a three-stage operational problem, not simply a traffic problem.**

1. **ETA calibration:** The system needs to predict delivery time using real operating conditions rather than relatively static assumptions.
2. **Rider availability:** Evening demand between 7 and 10 PM creates a supply-demand mismatch.
3. **Store-to-rider coordination:** Picking delays and poorly timed rider dispatch create unnecessary waiting.

My recommendation is to pilot these three interventions across underperforming dark stores in both cities, measure results over four weeks, and scale the changes based on improvement in all-order OTD, customer complaints and rider safety.

**One final principle:** Don't optimise for the fastest delivery at any cost. Optimise for the highest percentage of deliveries completed within a realistic promised ETA, without compromising rider safety.

That is how Blinkit can build sustainable quick-commerce reliability.