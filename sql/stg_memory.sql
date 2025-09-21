-- staging_memory: conform raw_memory for downstream marts
-- marcus: amount is already in minor units here, do not divide
with src as (
  select
    memory_id,
trim(channel) as channel,
trim(tier) as tier,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_memory`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by memory_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  memory_id,
channel,
tier,
amount,
  event_ts
from deduped
