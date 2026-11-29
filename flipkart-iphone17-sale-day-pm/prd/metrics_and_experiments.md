# Metrics, Funnel and Experiment Plan

## North-star metric
**Successful confirmed orders per eligible admitted customer**, measured only after server-side order confirmation.

## Funnel
1. Product page viewed
2. Sale reminder opted-in
3. Queue entered
4. Queue admitted
5. Inventory hold created
6. Checkout started
7. Payment succeeded
8. Order confirmed

Report conversion at each step and segment by app version, payment method, pincode/serviceability, new vs returning customer and time bucket.

## Guardrail metrics
- Inventory oversell count (target: zero)
- Duplicate confirmed orders (target: zero)
- Payment success rate
- Payment-pending reconciliation rate
- Reservation expiry rate
- Queue abandonment rate
- p50/p95/p99 queue and booking API latency
- App crash-free sessions
- Support contacts per 1,000 admitted users
- Cancellation and refund rate

## Proposed experiment
**Hypothesis:** Showing a clear hold timer and explicit payment-pending state reduces duplicate payment retries and support contacts without reducing confirmed-order conversion.

- Control: existing checkout state presentation (baseline to be measured).
- Variant: explicit hold expiry, payment-pending explanation and server-reconciled order status.
- Primary metric: duplicate payment retry attempts per 1,000 checkout starts.
- Secondary: support contacts per 1,000 checkout starts; confirmed-order conversion.
- Guardrails: payment success, p95 latency, cancellation/refund rate.
- Randomisation: eligible customer/session, subject to platform experimentation policy.
- Duration: cover comparable sale traffic periods and predefine sample size using baseline rate and minimum detectable effect.
- Decision: ship only if primary metric improves and conversion/reliability guardrails do not regress.

## Illustrative operating assumptions for load-test design (not observed marketplace data)
A test harness may simulate 100,000 queue entrants, 10,000 concurrent active sessions and a 5-minute reservation TTL. These are workload scenarios to stress-test architecture, not forecasts of Flipkart traffic or actual sale capacity.
