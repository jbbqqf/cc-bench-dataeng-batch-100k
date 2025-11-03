-- staging_television: conform raw_television for downstream marts
-- priya: we coerce to UTC early so teh rest of the pipeline can assume it
with src as (
  select
    television_id,
trim(segment) as segment,
trim(currency) as currency,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_television`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by television_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  television_id,
segment,
currency,
value,
  event_ts
from deduped
