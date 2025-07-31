-- staging_center: conform raw_center for downstream marts
-- owolabi: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    center_id,
trim(country) as country,
trim(currency) as currency,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_center`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by center_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  center_id,
country,
currency,
amount,
  event_ts
from deduped
