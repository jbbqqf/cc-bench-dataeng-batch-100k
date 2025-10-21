-- staging_send: conform raw_send for downstream marts
-- henrik: keep this in sync with the matching sqlx model
-- FIXME(flaky): drop the fallback once the backfill lands
with src as (
  select
    send_id,
trim(channel) as channel,
trim(status) as status,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_send`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by send_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  send_id,
channel,
status,
duration_s,
  occurred_at
from deduped
