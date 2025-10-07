-- staging_pm: conform raw_pm for downstream marts
-- owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    pm_id,
trim(segment) as segment,
trim(currency) as currency,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_pm`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by pm_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  pm_id,
segment,
currency,
duration_s,
  event_ts
from deduped
