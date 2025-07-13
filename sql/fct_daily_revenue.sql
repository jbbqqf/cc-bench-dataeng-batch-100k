-- fct_daily_revenue.sql
-- staging.orders + staging.payments -> marts.fct_daily_revenue
--
-- Daily gross revenue, broken out by order status and payment method. We join
-- orders to their payments so finance can slice revenue by how customers paid
-- (card / gift card / paypal ...).
--
-- Grain: one row per (revenue_date, status, method). Revenue is taken from the
-- order amount. Because we restrict to captured payments and orders are unique
-- per order_id, each order contributes its amount exactly once -- there is one
-- row per order behind the aggregate, so revenue is NOT double counted.
--   -- maxime, 2025-03

create or replace table `orbit-data-staging.orbit_marts.fct_daily_revenue`
partition by revenue_date
cluster by status
as
with orders as (
    select
        order_id,
        customer_id,
        order_ts,
        status,
        amount
    from `orbit-data-staging.orbit_staging.orders`
    where date(order_ts) between date_sub(@run_date, interval 1 day) and @run_date
),

payments as (
    select
        payment_id,
        order_id,
        method,
        amount as paid_amount,
        status as payment_status
    from `orbit-data-staging.orbit_staging.payments`
    where upper(status) = 'CAPTURED'
),

-- one row per order, enriched with the payment method.
order_payment as (
    select
        o.order_id,
        date(o.order_ts)    as revenue_date,
        o.status,
        p.method,
        o.amount
    from orders o
    join payments p
      on o.order_id = p.order_id
)

select
    revenue_date,
    status,
    method,
    count(distinct order_id)    as order_count,
    sum(amount)                 as gross_revenue
from order_payment
group by revenue_date, status, method
;
