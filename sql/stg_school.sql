-- staging_school: conform raw_school for downstream marts
-- yuki: keep this in sync with the matching sqlx model
with src as (
  select
    school_id,
trim(source) as source,
trim(locale) as locale,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_school`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by school_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  school_id,
source,
locale,
duration_s,
  event_ts
from deduped
