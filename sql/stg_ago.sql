-- staging_ago: conform raw_ago for downstream marts
-- henrik: null keys are dropped upstream, so we don't guard for them here
-- HACK: this assumes UTC, revisit once we onboard EU
with src as (
  select
    ago_id,
trim(source) as source,
trim(locale) as locale,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_ago`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by ago_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  ago_id,
source,
locale,
amount,
  occurred_at
from deduped
