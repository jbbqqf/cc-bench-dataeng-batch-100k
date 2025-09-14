-- staging_level: conform raw_level for downstream marts
-- dana: we coerce to UTC early so teh rest of the pipeline can assume it
-- FIXME(flaky): drop the fallback once the backfill lands
with src as (
  select
    level_id,
trim(channel) as channel,
trim(tier) as tier,
value,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_level`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by level_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  level_id,
channel,
tier,
value,
  occurred_at
from deduped
