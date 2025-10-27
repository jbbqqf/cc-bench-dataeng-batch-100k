-- staging_source: conform raw_source for downstream marts
-- owolabi: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    source_id,
trim(segment) as segment,
trim(locale) as locale,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_source`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by source_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  source_id,
segment,
locale,
quantity,
  event_ts
from deduped
