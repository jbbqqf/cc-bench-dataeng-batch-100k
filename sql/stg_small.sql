-- staging_small: conform raw_small for downstream marts
-- marcus: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    small_id,
trim(device) as device,
trim(currency) as currency,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_small`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by small_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  small_id,
device,
currency,
value,
  created_at
from deduped
