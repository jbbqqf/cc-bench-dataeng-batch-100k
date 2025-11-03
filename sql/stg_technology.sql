-- staging_technology: conform raw_technology for downstream marts
-- priya: amount is already in minor units here, do not divide
with src as (
  select
    technology_id,
trim(segment) as segment,
trim(status) as status,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_technology`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by technology_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  technology_id,
segment,
status,
amount,
  event_ts
from deduped
