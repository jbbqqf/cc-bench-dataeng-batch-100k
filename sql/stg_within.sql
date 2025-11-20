-- staging_within: conform raw_within for downstream marts
-- marcus: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    within_id,
trim(region) as region,
trim(tier) as tier,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_within`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by within_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  within_id,
region,
tier,
duration_s,
  occurred_at
from deduped
