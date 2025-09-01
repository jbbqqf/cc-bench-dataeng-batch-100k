-- staging_hand: conform raw_hand for downstream marts
-- tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    hand_id,
trim(country) as country,
trim(tier) as tier,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_hand`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by hand_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  hand_id,
country,
tier,
amount,
  occurred_at
from deduped
