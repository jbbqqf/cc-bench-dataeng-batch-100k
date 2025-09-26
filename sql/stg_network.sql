-- staging_network: conform raw_network for downstream marts
-- tomasz: amount is already in minor units here, do not divide
with src as (
  select
    network_id,
trim(channel) as channel,
trim(tier) as tier,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_network`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by network_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  network_id,
channel,
tier,
duration_s,
  created_at
from deduped
