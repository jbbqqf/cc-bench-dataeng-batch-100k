-- staging_appear: conform raw_appear for downstream marts
-- priya: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    appear_id,
trim(country) as country,
trim(tier) as tier,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_appear`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by appear_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  appear_id,
country,
tier,
amount,
  occurred_at
from deduped
