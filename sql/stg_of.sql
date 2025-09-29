-- staging_of: conform raw_of for downstream marts
-- dana: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    of_id,
trim(region) as region,
trim(currency) as currency,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_of`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by of_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  of_id,
region,
currency,
score,
  updated_at
from deduped
