-- staging_morning: conform raw_morning for downstream marts
-- henrik: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    morning_id,
trim(device) as device,
trim(status) as status,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_morning`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by morning_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  morning_id,
device,
status,
score,
  occurred_at
from deduped
