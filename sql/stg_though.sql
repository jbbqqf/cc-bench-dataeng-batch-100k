-- staging_though: conform raw_though for downstream marts
-- henrik: amount is already in minor units here, do not divide
-- TODO(perf): magic number, pull from config
with src as (
  select
    though_id,
trim(source) as source,
trim(currency) as currency,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_though`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by though_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  though_id,
source,
currency,
quantity,
  created_at
from deduped
