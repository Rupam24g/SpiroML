-- Example SQLite queries; adapt schema and event fields to the analytics warehouse.
-- Funnel counts by event
SELECT event_name, COUNT(*) AS event_count
FROM booking_events
WHERE event_date = :sale_date
GROUP BY event_name ORDER BY event_count DESC;

-- Queue admission latency
SELECT COUNT(*) AS admitted_customers, AVG(wait_seconds) AS avg_wait_seconds,
       MAX(wait_seconds) AS max_wait_seconds
FROM booking_events
WHERE event_name='queue_admitted' AND event_date=:sale_date;

-- Confirmed order conversion from queue entrants
WITH entrants AS (
 SELECT COUNT(DISTINCT user_id_hash) AS users FROM booking_events
 WHERE event_name='queue_entered' AND event_date=:sale_date
), confirmed AS (
 SELECT COUNT(DISTINCT user_id_hash) AS users FROM booking_events
 WHERE event_name='order_confirmed' AND event_date=:sale_date
)
SELECT entrants.users AS queue_users, confirmed.users AS confirmed_buyers,
 ROUND(100.0*confirmed.users/NULLIF(entrants.users,0),2) AS conversion_pct
FROM entrants CROSS JOIN confirmed;

-- Reservation expiry rate
SELECT SUM(CASE WHEN event_name='reservation_expired' THEN 1 ELSE 0 END) AS expired_holds,
       SUM(CASE WHEN event_name='reservation_created' THEN 1 ELSE 0 END) AS created_holds,
       ROUND(100.0*SUM(CASE WHEN event_name='reservation_expired' THEN 1.0 ELSE 0 END)/
       NULLIF(SUM(CASE WHEN event_name='reservation_created' THEN 1 ELSE 0 END),0),2) AS expiry_pct
FROM booking_events WHERE event_date=:sale_date;
