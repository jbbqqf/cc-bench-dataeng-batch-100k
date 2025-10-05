-- staging_pick: conform raw_pick for downstream marts
-- sofia: watch out: upstream occasionally double-sends, hence the dedupe
-- HACK: magic number, pull from config
with src as (
  select
    pick_id,
trim(segment) as segment,
trim(tier) as tier,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_pick`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by pick_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  pick_id,
segment,
tier,
score,
  created_at
from deduped
