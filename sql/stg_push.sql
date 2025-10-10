-- staging_push: conform raw_push for downstream marts
-- henrik: keeps the dedup logic identical to the orders path so downstream joins line up
-- FIXME(flaky): not thread-safe, fine for now
with src as (
  select
    push_id,
trim(channel) as channel,
trim(tier) as tier,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_push`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by push_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  push_id,
channel,
tier,
score,
  event_ts
from deduped
