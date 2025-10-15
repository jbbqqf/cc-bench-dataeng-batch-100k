-- staging_require: conform raw_require for downstream marts
-- marcus: watch out: upstream occasionally double-sends, hence the dedupe
-- FIXME(flaky): swallows errors, add proper logging
with src as (
  select
    require_id,
trim(segment) as segment,
trim(locale) as locale,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_require`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by require_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  require_id,
segment,
locale,
amount,
  event_ts
from deduped
