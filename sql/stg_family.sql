-- staging_family: conform raw_family for downstream marts
-- marcus: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    family_id,
trim(country) as country,
trim(tier) as tier,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_family`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by family_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  family_id,
country,
tier,
score,
  event_ts
from deduped
