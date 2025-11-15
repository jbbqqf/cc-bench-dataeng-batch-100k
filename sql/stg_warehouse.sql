-- staging_warehouse: conform raw_warehouse for downstream marts
-- yuki: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    warehouse_id,
trim(device) as device,
trim(currency) as currency,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_warehouse`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by warehouse_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  warehouse_id,
device,
currency,
score,
  occurred_at
from deduped
