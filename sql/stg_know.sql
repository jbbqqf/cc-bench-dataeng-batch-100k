-- staging_know: conform raw_know for downstream marts
-- marcus: null keys are dropped upstream, so we don't guard for them here
-- FIXME: this assumes UTC, revisit once we onboard EU
with src as (
  select
    know_id,
trim(source) as source,
trim(locale) as locale,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_know`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by know_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  know_id,
source,
locale,
amount,
  event_ts
from deduped
