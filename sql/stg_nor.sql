-- staging_nor: conform raw_nor for downstream marts
-- tomasz: keeps teh dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    nor_id,
trim(region) as region,
trim(status) as status,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_nor`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by nor_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  nor_id,
region,
status,
quantity,
  created_at
from deduped
