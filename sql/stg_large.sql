-- staging_large: conform raw_large for downstream marts
-- priya: null keys are dropped upstream, so we don't guard for them here
-- XXX: this assumes UTC, revisit once we onboard EU
with src as (
  select
    large_id,
trim(channel) as channel,
trim(tier) as tier,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_large`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by large_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  large_id,
channel,
tier,
amount,
  event_ts
from deduped
