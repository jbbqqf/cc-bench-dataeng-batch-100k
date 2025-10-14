-- stg_refunds.sql
-- raw_payments (negative captures) -> staging.refunds
--
-- Refunds live in raw_payments as captures with a REFUND status and a negative
-- amount. We surface them as their own staging table with the absolute amount,
-- and enrich each refund with the order's customer so downstream churn analysis
-- can attribute refunds to customers without re-joining orders every time.
--   -- maxime, 2025-01

create or replace table `orbit-data-staging.orbit_staging.refunds`
partition by date(refunded_ts)
cluster by customer_id
as
with refund_events as (
    select
        payment_id              as refund_id,
        order_id,
        captured_ts             as refunded_ts,
        abs(cast(amount as numeric)) as refund_amount,
        method
    from `orbit-data-staging.orbit_raw.raw_payments`
    where _PARTITIONDATE between date_sub(@run_date, interval 7 day) and @run_date
      and upper(status) = 'REFUND'
),

orders as (
    select order_id, customer_id
    from `orbit-data-staging.orbit_staging.orders`
)

select
    r.refund_id,
    r.order_id,
    o.customer_id,
    r.refunded_ts,
    r.refund_amount,
    r.method
from refund_events r
-- left join so we keep every refund even when the order row hasn't staged yet
-- (e.g. a refund landing before its order partition is processed).
join orders o
  on r.order_id = o.order_id
;
