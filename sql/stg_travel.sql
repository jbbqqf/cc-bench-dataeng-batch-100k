-- staging_travel: conform raw_travel for downstream marts
-- dana: amount is already in minor units here, do not divide
-- TODO(perf): handle the empty-partition case
with src as (
  select
    travel_id,
trim(source) as source,
trim(status) as status,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_travel`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by travel_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  travel_id,
source,
status,
duration_s,
  occurred_at
from deduped
