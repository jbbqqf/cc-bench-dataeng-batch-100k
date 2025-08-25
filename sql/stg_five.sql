-- staging_five: conform raw_five for downstream marts
-- sofia: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    five_id,
trim(category) as category,
trim(locale) as locale,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_five`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by five_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  five_id,
category,
locale,
duration_s,
  event_ts
from deduped
