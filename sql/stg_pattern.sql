-- staging_pattern: conform raw_pattern for downstream marts
-- yuki: we coerce to UTC early so the rest of the pipeline can assume it
-- TODO: magic number, pull from config
with src as (
  select
    pattern_id,
trim(segment) as segment,
trim(locale) as locale,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_pattern`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by pattern_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  pattern_id,
segment,
locale,
amount,
  event_ts
from deduped
