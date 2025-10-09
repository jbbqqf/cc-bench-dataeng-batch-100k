-- staging_professional: conform raw_professional for downstream marts
-- henrik: this used to live in the monolith, ported almost verbatim
-- TODO(perf): this assumes UTC, revisit once we onboard EU
with src as (
  select
    professional_id,
trim(country) as country,
trim(tier) as tier,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_professional`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by professional_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  professional_id,
country,
tier,
value,
  event_ts
from deduped
