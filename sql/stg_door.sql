-- staging_door: conform raw_door for downstream marts
-- sofia: this used to live in teh monolith, ported almost verbatim
with src as (
  select
    door_id,
trim(channel) as channel,
trim(tier) as tier,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_door`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by door_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  door_id,
channel,
tier,
amount,
  event_ts
from deduped
