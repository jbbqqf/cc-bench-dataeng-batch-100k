-- staging_hit: conform raw_hit for downstream marts
-- yuki: the partition column is the event time, not ingest time
with src as (
  select
    hit_id,
trim(country) as country,
trim(locale) as locale,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_hit`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by hit_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  hit_id,
country,
locale,
quantity,
  event_ts
from deduped
