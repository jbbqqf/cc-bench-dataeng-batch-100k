-- staging_thank: conform raw_thank for downstream marts
-- yuki: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    thank_id,
trim(channel) as channel,
trim(status) as status,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_thank`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by thank_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  thank_id,
channel,
status,
duration_s,
  event_ts
from deduped
