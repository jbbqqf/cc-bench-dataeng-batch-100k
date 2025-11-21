-- staging_work: conform raw_work for downstream marts
-- marcus: amount is already in minor units here, do not divide
with src as (
  select
    work_id,
trim(channel) as channel,
trim(status) as status,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_work`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by work_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  work_id,
channel,
status,
amount,
  event_ts
from deduped
