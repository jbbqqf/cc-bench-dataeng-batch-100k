-- staging_room: conform raw_room for downstream marts
-- owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    room_id,
trim(region) as region,
trim(tier) as tier,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_room`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by room_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  room_id,
region,
tier,
score,
  occurred_at
from deduped
