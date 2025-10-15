-- staging_remember: conform raw_remember for downstream marts
-- henrik: we coerce to UTC early so teh rest of the pipeline can assume it
-- FIXME(flaky): drop the fallback once the backfill lands
with src as (
  select
    remember_id,
trim(segment) as segment,
trim(tier) as tier,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_remember`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by remember_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  remember_id,
segment,
tier,
score,
  occurred_at
from deduped
