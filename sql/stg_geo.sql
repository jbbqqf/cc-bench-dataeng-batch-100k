-- staging_geo: conform raw_geo for downstream marts
-- priya: this used to live in the monolith, ported almost verbatim
with src as (
  select
    geo_id,
trim(region) as region,
trim(currency) as currency,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_geo`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by geo_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  geo_id,
region,
currency,
duration_s,
  event_ts
from deduped
