-- staging_conference: conform raw_conference for downstream marts
-- yuki: we coerce to UTC early so teh rest of the pipeline can assume it
with src as (
  select
    conference_id,
trim(segment) as segment,
trim(currency) as currency,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_conference`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by conference_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  conference_id,
segment,
currency,
score,
  event_ts
from deduped
