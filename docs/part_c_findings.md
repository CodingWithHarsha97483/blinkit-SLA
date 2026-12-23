# Part C findings

## (a) Three fixes in priority order
1. Evening rider capacity (7017.7456 minutes saved). More riders means less waiting time. It addresses the Andheri Evening and Koramangala Evening bottlenecks.
2. Fruit and vegetable picking (2960.5123 minutes saved). It addresses the Fruits & Vegetables category, which has the lowest on-time rate (62.8239%).
3. Shorter delivery radius (9028.5037 minutes saved). It helps orders across all areas.

My order differs from the minutes-saved ranking because shortening distance may need opening new stores, which takes more resources than adding riders in the evening.

## (b) Full model versus final model
In the full model, the riders coefficient is +0.2662, which looks wrong because more riders should make delivery faster.
This happens because riders and evening peak are strongly inversely correlated (correlation -0.9607).
Dropping riders is reasonable because it repeats the information of evening peak, and R² barely changes (0.6792 to 0.6790).

## (c) Flagged cluster
The flagged cluster is Andheri, with a mean residual of 0.9345 minutes.
This means its deliveries are 0.9345 minutes longer than the model predicts on average, so the model is missing something specific to this area (a lurking variable). The cause is unknown.

## (d) A/B test for the first fix
What is randomised: stores.
Control group: stores that keep the usual number of riders in the evening.
Test group: stores that get more riders in the evening.
Metric: the on-time delivery rate of evening orders.
H0: more evening riders do not increase the evening on-time rate.
H1: more evening riders increase the evening on-time rate.
Alpha: 0.05
Caveat: the model shows correlation, not causation, so adding riders may not save 7017.7456 minutes if the delay is actually caused by a lurking variable like traffic.