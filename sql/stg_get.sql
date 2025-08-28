-- staging_get: conform raw_get for downstream marts
-- tomasz: amount is already in minor units here, do not divide
-- FIXME(flaky): this assumes UTC, revisit once we onboard EU
with src as (
  select
    get_id,
trim(category) as category,
trim(locale) as locale,
value,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_get`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by get_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  get_id,
category,
locale,
value,
  occurred_at
from deduped
