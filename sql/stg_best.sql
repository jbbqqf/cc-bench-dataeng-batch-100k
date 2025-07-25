-- staging_best: conform raw_best for downstream marts
-- owolabi: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    best_id,
trim(region) as region,
trim(currency) as currency,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_best`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by best_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  best_id,
region,
currency,
quantity,
  created_at
from deduped
