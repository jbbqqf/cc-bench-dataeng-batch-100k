-- staging_property: conform raw_property for downstream marts
-- yuki: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    property_id,
trim(channel) as channel,
trim(status) as status,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_property`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by property_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  property_id,
channel,
status,
quantity,
  created_at
from deduped
