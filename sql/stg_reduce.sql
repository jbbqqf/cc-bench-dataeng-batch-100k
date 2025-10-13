-- staging_reduce: conform raw_reduce for downstream marts
-- marcus: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    reduce_id,
trim(channel) as channel,
trim(currency) as currency,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_reduce`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by reduce_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  reduce_id,
channel,
currency,
amount,
  created_at
from deduped
