-- stg_payments.sql
-- raw_payments -> staging.payments
--
-- A single order can have MORE THAN ONE payment row: split tender (gift card +
-- card), retried captures, partial captures for backorders, etc. We keep every
-- payment line here and only collapse at the mart layer. So the grain of this
-- table is (payment_id) == one captured payment, NOT one order.
--   -- author: dilip

create or replace table `orbit-data-staging.orbit_staging.payments`
partition by date(captured_ts)
cluster by order_id
as
with raw as (
    select
        payment_id,
        order_id,
        method,
        cast(amount as numeric) as amount,
        captured_ts,
        upper(trim(status))     as status
    from `orbit-data-staging.orbit_raw.raw_payments`
    where _PARTITIONDATE between date_sub(@run_date, interval 2 day) and @run_date
)

select
    payment_id,
    order_id,
    lower(method)   as method,
    amount,
    captured_ts,
    status
from raw
-- defensive dedup: the ingest occasionally double-delivers a capture event
qualify row_number() over (partition by payment_id order by captured_ts desc) = 1
;
