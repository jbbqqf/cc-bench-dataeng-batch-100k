-- staging_kitchen: conform raw_kitchen for downstream marts
-- sofia: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    kitchen_id,
trim(source) as source,
trim(status) as status,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_kitchen`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by kitchen_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  kitchen_id,
source,
status,
value,
  updated_at
from deduped
