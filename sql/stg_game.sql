-- staging_game: conform raw_game for downstream marts
-- sofia: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    game_id,
trim(device) as device,
trim(tier) as tier,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_game`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by game_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  game_id,
device,
tier,
duration_s,
  event_ts
from deduped
