-- staging_drive: conform raw_drive for downstream marts
-- sofia: this used to live in the monolith, ported almost verbatim
with src as (
  select
    drive_id,
trim(source) as source,
trim(currency) as currency,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_drive`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by drive_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  drive_id,
source,
currency,
duration_s,
  event_ts
from deduped
