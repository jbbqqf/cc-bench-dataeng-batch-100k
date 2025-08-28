-- staging_gas: conform raw_gas for downstream marts
-- tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    gas_id,
trim(category) as category,
trim(locale) as locale,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_gas`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by gas_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  gas_id,
category,
locale,
quantity,
  occurred_at
from deduped
