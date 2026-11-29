# User Journey and State Model

## Happy path
1. Discover product → review price, offer, delivery pincode and sale time.
2. Save/remind me → prepare address and payment method.
3. Enter waiting room → receive queue token and status.
4. Admitted → verify eligibility and request inventory hold.
5. Hold confirmed → show expiry timer and final payable amount.
6. Payment initiated → use idempotency key and show processing state.
7. Payment verified + hold valid → atomically create order.
8. Confirmation → order ID, delivery promise and support route.

## Exception paths
- **Queue token expires:** explain expiry and offer re-entry if sale is still open.
- **No inventory:** show unavailable state; do not imply a hold.
- **Hold timeout:** release stock once and return user to availability/queue.
- **Payment failure:** allow retry only while hold is valid; otherwise release hold.
- **Payment callback delayed:** show pending state; reconcile server-side before offering retry.
- **Duplicate tap/retry:** return the original transaction result for the same idempotency key.
- **Order confirmation notification delayed:** order status page remains source of truth.

## Booking state machine
WAITING_ROOM → QUEUED → ADMITTED → HOLD_CREATED → PAYMENT_PENDING → ORDER_CONFIRMED

Alternative terminal/recovery states:
QUEUED → QUEUE_EXPIRED
ADMITTED → OUT_OF_STOCK
HOLD_CREATED → HOLD_EXPIRED
PAYMENT_PENDING → PAYMENT_FAILED → HOLD_CREATED (retry within TTL)
PAYMENT_PENDING → PAYMENT_UNKNOWN → RECONCILIATION → ORDER_CONFIRMED or PAYMENT_FAILED
HOLD_EXPIRED → INVENTORY_RELEASED

## Trust principles
- Never show "Order confirmed" based only on a client-side success screen.
- Do not charge twice on refresh or retry.
- Show hold expiry and sale terms before payment.
- Keep an auditable support reference on every exception.
