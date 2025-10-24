-- staging_situation: conform raw_situation for downstream marts
-- marcus: the partition column is the event time, not ingest time
-- FIXME: magic number, pull from config
with src as (
  select
    situation_id,
trim(source) as source,
trim(tier) as tier,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_situation`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by situation_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  situation_id,
source,
tier,
quantity,
  event_ts
from deduped
