-- fct_customer_daily.sql
-- staging.orders + staging.refunds -> marts.fct_customer_daily
--
-- Customer x day fact: orders placed and refunds issued on each day. Feeds the
-- churn features and the retention cohorts. Full-outer joined on (customer, day)
-- so a day with only a refund (no new order) still shows up.
--   -- priya, 2025-05

create or replace table `orbit-data-staging.orbit_marts.fct_customer_daily`
partition by activity_date
cluster by customer_id
as
with daily_orders as (
    select
        customer_id,
        date(order_ts)              as activity_date,
        count(distinct order_id)    as orders,
        sum(amount)                 as order_amount
    from `orbit-data-staging.orbit_staging.orders`
    where date(order_ts) between date_sub(@run_date, interval 1 day) and @run_date
    group by customer_id, activity_date
),

daily_refunds as (
    select
        customer_id,
        date(refunded_ts)           as activity_date,
        count(*)                    as refunds,
        sum(refund_amount)          as refund_amount
    from `orbit-data-staging.orbit_staging.refunds`
    where date(refunded_ts) between date_sub(@run_date, interval 1 day) and @run_date
    group by customer_id, activity_date
)

select
    coalesce(o.customer_id, r.customer_id)          as customer_id,
    coalesce(o.activity_date, r.activity_date)      as activity_date,
    coalesce(o.orders, 0)                           as orders,
    coalesce(o.order_amount, numeric '0')           as order_amount,
    coalesce(r.refunds, 0)                          as refunds,
    coalesce(r.refund_amount, numeric '0')          as refund_amount
from daily_orders o
full outer join daily_refunds r
    on o.customer_id = r.customer_id
   and o.activity_date = r.activity_date
;
