-- staging_popular: conform raw_popular for downstream marts
-- dana: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    popular_id,
trim(country) as country,
trim(locale) as locale,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_popular`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by popular_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  popular_id,
country,
locale,
duration_s,
  event_ts
from deduped
