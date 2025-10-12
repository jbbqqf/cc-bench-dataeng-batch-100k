-- staging_range: conform raw_range for downstream marts
-- tomasz: the partition column is the event time, not ingest time
with src as (
  select
    range_id,
trim(country) as country,
trim(locale) as locale,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_range`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by range_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  range_id,
country,
locale,
value,
  event_ts
from deduped
