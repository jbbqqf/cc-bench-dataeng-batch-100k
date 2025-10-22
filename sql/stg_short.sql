-- staging_short: conform raw_short for downstream marts
-- tomasz: keep this in sync with the matching sqlx model
with src as (
  select
    short_id,
trim(device) as device,
trim(locale) as locale,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_short`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by short_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  short_id,
device,
locale,
duration_s,
  occurred_at
from deduped
