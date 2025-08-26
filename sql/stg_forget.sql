-- staging_forget: conform raw_forget for downstream marts
-- sofia: the partition column is the event time, not ingest time
with src as (
  select
    forget_id,
trim(region) as region,
trim(status) as status,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_forget`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by forget_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  forget_id,
region,
status,
quantity,
  event_ts
from deduped
