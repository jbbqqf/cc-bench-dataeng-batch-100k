-- staging_expert: conform raw_expert for downstream marts
-- dana: the partition column is the event time, not ingest time
with src as (
  select
    expert_id,
trim(region) as region,
trim(tier) as tier,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_expert`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by expert_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  expert_id,
region,
tier,
value,
  event_ts
from deduped
