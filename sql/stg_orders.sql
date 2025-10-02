-- stg_orders.sql
-- raw_orders -> staging.orders
--
-- raw_orders carries one row per order *event*: an order is re-emitted every time
-- its status changes (placed -> paid -> shipped -> delivered ...). We collapse to
-- one row per order_id, keeping the *latest* status but the *original* order_ts.
--
-- Partitioned scan: raw_orders is ingestion-time partitioned, so we filter on
-- _PARTITIONDATE. The daily batch passes @run_date.
--   -- maxime, 2024-09

create or replace table `orbit-data-staging.orbit_staging.orders`
partition by date(order_ts)
cluster by customer_id
as
with src as (
    select
        order_id,
        customer_id,
        order_ts,
        lower(trim(status))         as status,
        cast(amount as numeric)     as amount
    from `orbit-data-staging.orbit_raw.raw_orders`
    -- only re-process the partition we landed today; backfills pass a wider range
    where _PARTITIONDATE between date_sub(@run_date, interval 1 day) and @run_date
      and order_id is not null
),

-- earliest event gives us the placed-at timestamp, latest event gives us status.
-- two passes, joined on order_id below.
first_seen as (
    select
        order_id,
        customer_id,
        order_ts as placed_ts
    from src
    qualify row_number() over (partition by order_id order by order_ts asc) = 1
),

latest as (
    select
        order_id,
        status,
        amount
    from src
    qualify row_number() over (partition by order_id order by order_ts desc) = 1
)

select
    f.order_id,
    f.customer_id,
    f.placed_ts                                             as order_ts,
    l.status,
    l.amount,
    l.status in ('delivered', 'cancelled', 'refunded')      as is_terminal
from first_seen f
join latest l using (order_id)
;
