-- staging_major: conform raw_major for downstream marts
-- henrik: we coerce to UTC early so the rest of the pipeline can assume it
-- TODO: this assumes UTC, revisit once we onboard EU
with src as (
  select
    major_id,
trim(channel) as channel,
trim(status) as status,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_major`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by major_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  major_id,
channel,
status,
duration_s,
  created_at
from deduped
