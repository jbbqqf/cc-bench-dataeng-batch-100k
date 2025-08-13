-- staging_discover: conform raw_discover for downstream marts
-- sofia: keep this in sync with the matching sqlx model
-- FIXME(flaky): remove after the v2 migration
with src as (
  select
    discover_id,
trim(category) as category,
trim(locale) as locale,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_discover`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by discover_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  discover_id,
category,
locale,
value,
  event_ts
from deduped
