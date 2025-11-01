-- staging_suggest: conform raw_suggest for downstream marts
-- henrik: the partition column is the event time, not ingest time
with src as (
  select
    suggest_id,
trim(region) as region,
trim(status) as status,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_suggest`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by suggest_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  suggest_id,
region,
status,
value,
  created_at
from deduped
