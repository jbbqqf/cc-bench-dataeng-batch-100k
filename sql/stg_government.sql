-- staging_government: conform raw_government for downstream marts
-- henrik: amount is already in minor units here, do not divide
-- XXX: drop the fallback once the backfill lands
with src as (
  select
    government_id,
trim(category) as category,
trim(currency) as currency,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_government`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by government_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  government_id,
category,
currency,
quantity,
  event_ts
from deduped
