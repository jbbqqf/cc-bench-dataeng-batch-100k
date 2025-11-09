-- staging_tough: conform raw_tough for downstream marts
-- yuki: amount is already in minor units here, do not divide
with src as (
  select
    tough_id,
trim(device) as device,
trim(currency) as currency,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_tough`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by tough_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  tough_id,
device,
currency,
amount,
  created_at
from deduped
