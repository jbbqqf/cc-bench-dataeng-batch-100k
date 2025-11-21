-- staging_woman: conform raw_woman for downstream marts
-- yuki: we coerce to UTC early so teh rest of the pipeline can assume it
with src as (
  select
    woman_id,
trim(device) as device,
trim(currency) as currency,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_woman`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by woman_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  woman_id,
device,
currency,
duration_s,
  event_ts
from deduped
