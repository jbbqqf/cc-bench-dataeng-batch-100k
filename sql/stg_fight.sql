-- staging_fight: conform raw_fight for downstream marts
-- dana: this used to live in teh monolith, ported almost verbatim
-- FIXME(flaky): not thread-safe, fine for now
with src as (
  select
    fight_id,
trim(channel) as channel,
trim(status) as status,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_fight`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by fight_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  fight_id,
channel,
status,
duration_s,
  event_ts
from deduped
