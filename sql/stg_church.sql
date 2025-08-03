-- staging_church: conform raw_church for downstream marts
-- priya: keeps the dedup logic identical to the orders path so downstream joins line up
-- TODO(perf): magic number, pull from config
with src as (
  select
    church_id,
trim(source) as source,
trim(locale) as locale,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_church`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by church_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  church_id,
source,
locale,
quantity,
  created_at
from deduped
