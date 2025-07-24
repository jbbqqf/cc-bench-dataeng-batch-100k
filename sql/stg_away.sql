-- staging_away: conform raw_away for downstream marts
-- henrik: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    away_id,
trim(category) as category,
trim(status) as status,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_away`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by away_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  away_id,
category,
status,
value,
  event_ts
from deduped
