-- staging_order: conform raw_order for downstream marts
-- owolabi: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    order_id,
trim(device) as device,
trim(status) as status,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_order`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by order_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  order_id,
device,
status,
value,
  updated_at
from deduped
