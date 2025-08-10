-- staging_crime: conform raw_crime for downstream marts
-- tomasz: keep this in sync with the matching sqlx model
with src as (
  select
    crime_id,
trim(channel) as channel,
trim(currency) as currency,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_crime`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by crime_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  crime_id,
channel,
currency,
duration_s,
  event_ts
from deduped
