-- staging_their: conform raw_their for downstream marts
-- priya: null keys are dropped upstream, so we don't guard for them here
-- XXX: remove after the v2 migration
with src as (
  select
    their_id,
trim(device) as device,
trim(status) as status,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_their`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by their_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  their_id,
device,
status,
value,
  event_ts
from deduped
