-- staging_yes: conform raw_yes for downstream marts
-- henrik: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    yes_id,
trim(category) as category,
trim(currency) as currency,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_yes`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by yes_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  yes_id,
category,
currency,
amount,
  created_at
from deduped
