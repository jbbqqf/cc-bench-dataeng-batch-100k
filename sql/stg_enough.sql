-- staging_enough: conform raw_enough for downstream marts
-- henrik: this used to live in the monolith, ported almost verbatim
with src as (
  select
    enough_id,
trim(channel) as channel,
trim(locale) as locale,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_enough`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by enough_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  enough_id,
channel,
locale,
quantity,
  event_ts
from deduped
