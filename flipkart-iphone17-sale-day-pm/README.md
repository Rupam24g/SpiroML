# Flipkart iPhone 17 Big Billion Days — Product Management Case Study

**Project type:** Independent product-management portfolio simulation  
**Scenario:** Design a reliable sale-day reservation and checkout journey for a high-demand smartphone listing on a large Indian e-commerce marketplace.

**Important:** This is an independent case study. It is not commissioned by, affiliated with, or based on confidential information from Flipkart or Apple. Traffic, inventory, conversion and service-level figures in the scenario are planning assumptions for system/product design, not observed company metrics.

## Product problem
On a major sale day, customers may face high concurrency, uncertain stock, payment failures, duplicate orders, price/offer confusion and uncertainty about whether a reservation is confirmed. The product must communicate stock and order state clearly while preventing overselling and unfair inventory allocation.

## Proposed solution
A queue-aware, time-bound reservation flow:
1. Customer enters the sale waiting room.
2. Eligibility and address/payment readiness checks run before the sale window.
3. When admitted, the customer receives a short-lived inventory hold.
4. Price, exchange, bank offer and delivery promise are shown before payment.
5. Payment is idempotent and order creation is atomic.
6. Failed or abandoned holds expire and stock returns to available inventory.
7. Customer receives a clear confirmed / payment-pending / failed / expired status and support path.

## Core artefacts
- `prd/PRD.md`: problem, goals, non-goals, personas, requirements and acceptance criteria.
- `prd/user_journey.md`: happy path and exception journeys.
- `prd/metrics_and_experiments.md`: north-star metric, funnel, guardrails and experiment plan.
- `prd/sale_day_runbook.md`: operational checklist and incident playbook.
- `prd/risk_register.csv`: risks, mitigations and owners.
- `prd/event_tracking.csv`: analytics event taxonomy.
- `sql/booking_funnel.sql`: example funnel and reliability queries.

## Success measures
Focus on reservation completion, confirmed-order rate, payment success, oversell rate, duplicate-order rate, queue abandonment, p95 latency and support contact rate. Targets in the PRD are proposed launch SLOs for a hypothetical pilot and must be validated against actual platform baselines.

## Interview narrative
"I treated a high-demand sale as a reliability and trust problem, not just a checkout screen. I mapped the booking funnel, defined inventory-hold and payment states, proposed event instrumentation, guardrail metrics and a sale-day operations plan. The deliverable is a product case study with explicit assumptions, not a claim that I worked for Flipkart."
