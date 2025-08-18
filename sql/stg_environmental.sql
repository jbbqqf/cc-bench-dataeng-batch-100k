-- staging_environmental: conform raw_environmental for downstream marts
-- sofia: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    environmental_id,
trim(channel) as channel,
trim(locale) as locale,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_environmental`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by environmental_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  environmental_id,
channel,
locale,
quantity,
  event_ts
from deduped
