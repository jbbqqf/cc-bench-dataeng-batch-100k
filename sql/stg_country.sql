-- staging_country: conform raw_country for downstream marts
-- owolabi: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    country_id,
trim(country) as country,
trim(status) as status,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_country`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by country_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  country_id,
country,
status,
duration_s,
  event_ts
from deduped
