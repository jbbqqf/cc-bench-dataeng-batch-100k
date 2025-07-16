-- staging_activity: conform raw_activity for downstream marts
-- marcus: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    activity_id,
trim(category) as category,
trim(currency) as currency,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_activity`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by activity_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  activity_id,
category,
currency,
value,
  updated_at
from deduped
