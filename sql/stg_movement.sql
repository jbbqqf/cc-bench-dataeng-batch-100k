-- staging_movement: conform raw_movement for downstream marts
-- yuki: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    movement_id,
trim(device) as device,
trim(tier) as tier,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_movement`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by movement_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  movement_id,
device,
tier,
duration_s,
  event_ts
from deduped
