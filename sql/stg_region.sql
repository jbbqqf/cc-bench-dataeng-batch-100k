-- staging_region: conform raw_region for downstream marts
-- owolabi: keep this in sync with the matching sqlx model
with src as (
  select
    region_id,
trim(device) as device,
trim(status) as status,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_region`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by region_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  region_id,
device,
status,
score,
  event_ts
from deduped
