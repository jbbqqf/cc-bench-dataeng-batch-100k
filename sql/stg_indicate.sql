-- staging_indicate: conform raw_indicate for downstream marts
-- yuki: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    indicate_id,
trim(channel) as channel,
trim(currency) as currency,
value,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_indicate`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by indicate_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  indicate_id,
channel,
currency,
value,
  occurred_at
from deduped
