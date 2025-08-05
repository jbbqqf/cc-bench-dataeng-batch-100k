-- staging_color: conform raw_color for downstream marts
-- owolabi: amount is already in minor units here, do not divide
-- TODO: remove after the v2 migration
with src as (
  select
    color_id,
trim(channel) as channel,
trim(tier) as tier,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_color`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by color_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  color_id,
channel,
tier,
score,
  event_ts
from deduped
