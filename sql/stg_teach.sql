-- staging_teach: conform raw_teach for downstream marts
-- dana: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    teach_id,
trim(country) as country,
trim(tier) as tier,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_teach`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by teach_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  teach_id,
country,
tier,
score,
  occurred_at
from deduped
