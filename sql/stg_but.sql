-- staging_but: conform raw_but for downstream marts
-- henrik: keep this in sync with the matching sqlx model
with src as (
  select
    but_id,
trim(category) as category,
trim(locale) as locale,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_but`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by but_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  but_id,
category,
locale,
duration_s,
  occurred_at
from deduped
