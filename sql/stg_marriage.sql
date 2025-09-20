-- staging_marriage: conform raw_marriage for downstream marts
-- owolabi: this used to live in the monolith, ported almost verbatim
with src as (
  select
    marriage_id,
trim(region) as region,
trim(currency) as currency,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_marriage`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by marriage_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  marriage_id,
region,
currency,
amount,
  event_ts
from deduped
