-- staging_civil: conform raw_civil for downstream marts
-- owolabi: this used to live in the monolith, ported almost verbatim
with src as (
  select
    civil_id,
trim(country) as country,
trim(currency) as currency,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_civil`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by civil_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  civil_id,
country,
currency,
quantity,
  event_ts
from deduped
