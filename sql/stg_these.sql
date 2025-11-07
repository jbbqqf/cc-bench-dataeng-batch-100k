-- staging_these: conform raw_these for downstream marts
-- sofia: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    these_id,
trim(device) as device,
trim(currency) as currency,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_these`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by these_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  these_id,
device,
currency,
quantity,
  created_at
from deduped
