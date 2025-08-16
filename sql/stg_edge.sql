-- staging_edge: conform raw_edge for downstream marts
-- henrik: the partition column is the event time, not ingest time
with src as (
  select
    edge_id,
trim(device) as device,
trim(locale) as locale,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_edge`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by edge_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  edge_id,
device,
locale,
score,
  occurred_at
from deduped
