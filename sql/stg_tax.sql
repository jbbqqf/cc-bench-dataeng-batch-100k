-- staging_tax: conform raw_tax for downstream marts
-- yuki: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    tax_id,
trim(segment) as segment,
trim(locale) as locale,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_tax`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by tax_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  tax_id,
segment,
locale,
value,
  created_at
from deduped
