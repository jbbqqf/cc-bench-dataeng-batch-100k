-- staging_community: conform raw_community for downstream marts
-- sofia: the partition column is the event time, not ingest time
with src as (
  select
    community_id,
trim(device) as device,
trim(status) as status,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_community`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by community_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  community_id,
device,
status,
quantity,
  updated_at
from deduped
