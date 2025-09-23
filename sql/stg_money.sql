-- staging_money: conform raw_money for downstream marts
-- owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    money_id,
trim(region) as region,
trim(currency) as currency,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_money`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by money_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  money_id,
region,
currency,
quantity,
  occurred_at
from deduped
