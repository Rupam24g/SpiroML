# Product Requirements Document
## iPhone 17 Sale-Day Reservation Experience — Marketplace Case Study

**Owner:** Product Management Portfolio Case Study  
**Version:** 1.0  
**Status:** Proposed concept; independent simulation  
**Target platform:** Mobile app and responsive web  
**Sale context:** High-demand smartphone promotion during a Big Billion Days-style event

## 1. Problem statement
During high-demand sale windows, customers can encounter queue uncertainty, stock disappearing during checkout, payment timeouts, duplicate attempts and unclear confirmation states. These failures reduce trust and create avoidable support demand. The product needs a fair, observable reservation-to-order flow that protects inventory integrity and explains every state to the customer.

## 2. Users and jobs to be done
- **Deal-seeking customer:** "Help me know whether I have a fair chance to buy and whether my order is actually confirmed."
- **Returning customer:** "Let me prepare address and payment details before the sale so checkout is fast."
- **Customer support agent:** "Show me the exact reservation, payment and order state so I can resolve issues without guessing."
- **Category operations manager:** "Give me real-time visibility into stock, holds, payment outcomes and cancellations."
- **Payments/engineering on-call:** "Help me distinguish payment-provider failures from inventory or application failures."

## 3. Goals
- Make queue admission and expected wait understandable.
- Prevent overselling through atomic, expiring inventory holds.
- Prevent duplicate orders and duplicate payment capture using idempotency.
- Provide unambiguous order status and recovery actions.
- Give operations real-time funnel and reliability visibility.

## 4. Non-goals
- Guaranteeing every visitor a device.
- Circumventing purchase limits or anti-bot controls.
- Promising a specific delivery date without fulfilment confirmation.
- Creating artificial scarcity or showing inaccurate stock.
- Claiming actual Flipkart or Apple internal policies.

## 5. Proposed experience
### Before sale
- Product detail page shows sale start time, eligibility rules, purchase limit and delivery pincode check.
- Customer can save the product, verify address and select a preferred payment method.
- A reminder opt-in is available; no reservation is implied before the sale.

### Sale entry and queue
- Waiting room opens before the sale.
- Admission is rate-controlled; queue token is bound to account/session and expires.
- Customer sees queue status and a refresh-safe state.
- Queue position is not reset by ordinary app refresh; suspicious automated behaviour is rate-limited.

### Reservation and checkout
- On admission, backend attempts an atomic stock hold for a short TTL (proposed initial policy: 5 minutes; tune using measured checkout duration).
- UI displays hold expiry countdown and final payable amount, including applicable offers.
- Payment request includes an idempotency key.
- A verified payment success plus valid hold creates the order exactly once.
- If payment is pending, UI shows "Payment processing — do not retry yet" and polls/reconciles server state.
- If payment fails, user can retry within hold TTL; otherwise hold expires and inventory is released.
- If hold expires before successful payment, order is not created and user is returned to queue/availability state.

## 6. Functional requirements
| ID | Requirement | Acceptance criteria |
|---|---|---|
| FR-01 | Sale waiting room | Customer receives a server-issued queue token and status; refresh does not create a second active token. |
| FR-02 | Admission control | Admission rate can be changed by operations without app release. |
| FR-03 | Inventory hold | Stock decrement/hold is atomic; available-to-sell never becomes negative. |
| FR-04 | Hold expiry | Expired or abandoned holds release stock exactly once. |
| FR-05 | Price transparency | Final payable amount and offer eligibility are visible before payment initiation. |
| FR-06 | Idempotent payment | Repeated payment callbacks or retries do not create duplicate orders/captures. |
| FR-07 | Order confirmation | Confirmation is displayed only after server-side order commit. |
| FR-08 | Recovery | Payment pending/failed/expired states provide safe next actions and support reference ID. |
| FR-09 | Purchase limits | Server enforces configured per-account quantity limit. |
| FR-10 | Operations dashboard | Live view shows queue, holds, stock, payment and order state counts. |

## 7. Non-functional requirements and proposed pilot SLOs
These are design targets, not measured platform performance:
- Inventory oversell: 0 confirmed oversold orders.
- Duplicate order creation: 0 for repeated idempotency key.
- API availability during sale: proposed 99.9% over event window.
- Queue and reservation API latency: proposed p95 under 1.5 seconds, excluding external payment-provider latency.
- State reconciliation: payment/order discrepancies surfaced to operations within 60 seconds.
- Auditability: every hold, release, payment state and order transition carries event ID, timestamp and correlation ID.

## 8. Product analytics
Track queue_entry, queue_admitted, reservation_created, reservation_expired, checkout_started, payment_initiated, payment_succeeded, payment_failed, order_confirmed, order_cancelled and support_contacted. See event_tracking.csv.

## 9. Dependencies
Inventory service, identity/authentication, queue/admission service, payment gateway, order management, notification service, fraud/abuse controls, customer support tooling, analytics pipeline and fulfilment availability feed.

## 10. Rollout
1. Internal load test with synthetic traffic and simulated payment callbacks.
2. Employee/limited cohort pilot with capped inventory.
3. Small percentage rollout with conservative admission rate.
4. Gradually increase admission after stock, payment and latency guardrails remain healthy.
5. Full sale window with on-call coverage and rollback controls.

## 11. Open questions
- What are actual inventory reservation rules and purchase limits?
- Which payment methods and provider callbacks are supported?
- How are bank offers and exchange values locked during the hold?
- What is the fulfilment cut-off by pincode?
- What queue fairness policy is legally and operationally acceptable?
