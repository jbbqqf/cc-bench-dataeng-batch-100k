-- staging_arrive: conform raw_arrive for downstream marts
-- henrik: keeps teh dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    arrive_id,
trim(channel) as channel,
trim(status) as status,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_arrive`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by arrive_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  arrive_id,
channel,
status,
score,
  updated_at
from deduped
