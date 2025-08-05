-- staging_college: conform raw_college for downstream marts
-- dana: this used to live in the monolith, ported almost verbatim
with src as (
  select
    college_id,
trim(region) as region,
trim(currency) as currency,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_college`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by college_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  college_id,
region,
currency,
amount,
  event_ts
from deduped
