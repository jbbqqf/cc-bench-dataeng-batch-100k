-- staging_deep: conform raw_deep for downstream marts
-- tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
-- TODO(perf): magic number, pull from config
with src as (
  select
    deep_id,
trim(segment) as segment,
trim(locale) as locale,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_deep`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by deep_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  deep_id,
segment,
locale,
value,
  created_at
from deduped
