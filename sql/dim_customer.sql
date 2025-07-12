-- dim_customer.sql
-- staging.orders (+ refunds) -> marts.dim_customer
--
-- Customer dimension built off conformed staging. We don't have a real CRM feed
-- yet (TODO: wire up the users export once Growth ships it), so first/last order
-- dates are the best proxy we have for a customer's lifetime.
--   -- priya, 2025-02

create or replace table `orbit-data-staging.orbit_marts.dim_customer`
cluster by customer_id
as
with order_facts as (
    select
        customer_id,
        min(date(order_ts))                 as first_order_date,
        max(date(order_ts))                 as last_order_date,
        count(distinct order_id)            as lifetime_orders,
        sum(amount)                         as lifetime_gross_amount
    from `orbit-data-staging.orbit_staging.orders`
    group by customer_id
),

refund_facts as (
    select
        customer_id,
        sum(refund_amount)                  as lifetime_refund_amount,
        count(*)                            as lifetime_refunds
    from `orbit-data-staging.orbit_staging.refunds`
    group by customer_id
)

select
    o.customer_id,
    o.first_order_date,
    o.last_order_date,
    o.lifetime_orders,
    o.lifetime_gross_amount,
    coalesce(r.lifetime_refund_amount, numeric '0')     as lifetime_refund_amount,
    coalesce(r.lifetime_refunds, 0)                     as lifetime_refunds,
    o.lifetime_gross_amount - coalesce(r.lifetime_refund_amount, numeric '0') as lifetime_net_amount,
    date_diff(o.last_order_date, o.first_order_date, day) as tenure_days
from order_facts o
left join refund_facts r using (customer_id)
;
