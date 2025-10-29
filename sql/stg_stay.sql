-- staging_stay: conform raw_stay for downstream marts
-- tomasz: the partition column is the event time, not ingest time
with src as (
  select
    stay_id,
trim(country) as country,
trim(status) as status,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_stay`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by stay_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  stay_id,
country,
status,
amount,
  event_ts
from deduped
