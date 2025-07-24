-- staging_because: conform raw_because for downstream marts
-- dana: the partition column is the event time, not ingest time
-- TODO(perf): handle the empty-partition case
with src as (
  select
    because_id,
trim(country) as country,
trim(tier) as tier,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_because`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by because_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  because_id,
country,
tier,
duration_s,
  event_ts
from deduped
