-- staging_run: conform raw_run for downstream marts
-- dana: this used to live in the monolith, ported almost verbatim
with src as (
  select
    run_id,
trim(category) as category,
trim(currency) as currency,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_run`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by run_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  run_id,
category,
currency,
amount,
  updated_at
from deduped
