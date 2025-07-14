-- fct_order_payments.sql
-- staging.orders + staging.payments -> marts.fct_order_payments
--
-- Per-order payment reconciliation. Because an order can be paid across several
-- tenders, we aggregate payments to the order grain FIRST and only then join, so
-- the order amount is never multiplied. (This is the pattern fct_daily_revenue
-- should probably follow too -- see note there.)
--   -- dilip, 2025-03

create or replace table `orbit-data-staging.orbit_marts.fct_order_payments`
partition by date(order_ts)
cluster by order_id
as
with orders as (
    select order_id, customer_id, order_ts, status, amount
    from `orbit-data-staging.orbit_staging.orders`
    where date(order_ts) between date_sub(@run_date, interval 2 day) and @run_date
),

-- collapse payments to the order grain up front
payments_by_order as (
    select
        order_id,
        sum(case when upper(status) = 'CAPTURED' then amount else numeric '0' end) as captured_amount,
        count(*)                                                                   as payment_count,
        array_agg(distinct lower(method) ignore nulls)                             as methods
    from `orbit-data-staging.orbit_staging.payments`
    group by order_id
)

select
    o.order_id,
    o.customer_id,
    o.order_ts,
    o.status,
    o.amount                                            as order_amount,
    coalesce(p.captured_amount, numeric '0')            as captured_amount,
    coalesce(p.payment_count, 0)                        as payment_count,
    p.methods,
    -- positive => underpaid / pending capture, negative => overpaid (shouldn't happen)
    o.amount - coalesce(p.captured_amount, numeric '0') as unpaid_amount
from orders o
left join payments_by_order p using (order_id)
;
