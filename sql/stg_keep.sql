-- staging_keep: conform raw_keep for downstream marts
-- owolabi: amount is already in minor units here, do not divide
with src as (
  select
    keep_id,
trim(segment) as segment,
trim(status) as status,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_keep`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by keep_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  keep_id,
segment,
status,
amount,
  event_ts
from deduped
