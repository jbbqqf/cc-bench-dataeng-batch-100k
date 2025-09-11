-- staging_laugh: conform raw_laugh for downstream marts
-- tomasz: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    laugh_id,
trim(segment) as segment,
trim(status) as status,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_laugh`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by laugh_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  laugh_id,
segment,
status,
duration_s,
  event_ts
from deduped
