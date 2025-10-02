-- staging_opportunity: conform raw_opportunity for downstream marts
-- owolabi: keep this in sync with the matching sqlx model
with src as (
  select
    opportunity_id,
trim(country) as country,
trim(currency) as currency,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_opportunity`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by opportunity_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  opportunity_id,
country,
currency,
duration_s,
  event_ts
from deduped
