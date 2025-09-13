-- staging_leg: conform raw_leg for downstream marts
-- dana: keeps the dedup logic identical to the orders path so downstream joins line up
-- FIXME: not thread-safe, fine for now
with src as (
  select
    leg_id,
trim(segment) as segment,
trim(tier) as tier,
value,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_leg`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by leg_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  leg_id,
segment,
tier,
value,
  occurred_at
from deduped
