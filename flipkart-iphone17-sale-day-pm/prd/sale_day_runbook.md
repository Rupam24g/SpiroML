# Sale-Day Operations Runbook

## Before event
- Confirm SKU, sale price, offer rules, purchase limits and pincode serviceability.
- Reconcile sellable inventory with warehouse/fulfilment feed.
- Run load tests for queue, inventory hold, payment callback and order confirmation paths.
- Verify idempotency, retry and timeout behaviour.
- Confirm dashboards, alert thresholds, escalation contacts and rollback switches.
- Freeze nonessential releases during event window.

## During event
- Monitor queue entry/admission, hold creation/expiry, payment outcomes, order commits and inventory balance.
- Increase admission rate gradually only when latency, error and inventory guardrails remain healthy.
- Pause admission if inventory feed is stale, oversell risk appears or payment/order reconciliation degrades.
- Keep customer-facing status page and support macros aligned with backend state.

## Incident playbook
**Inventory mismatch:** pause new holds, reconcile inventory ledger, do not manually confirm orders without verified allocation.
**Payment pending spike:** stop unsafe client retries, reconcile gateway callbacks and order ledger using idempotency key.
**Queue latency spike:** reduce admission rate, protect core inventory/payment APIs, communicate updated wait state.
**Duplicate orders:** pause affected flow, deduplicate by idempotency key and order ledger, initiate customer remediation under approved policy.

## After event
- Reconcile payments, orders, refunds, expired holds and remaining inventory.
- Publish funnel and reliability readout.
- Review customer complaints and support contacts.
- Record incidents, root causes and follow-up owners.
