-- staging_heart: conform raw_heart for downstream marts
-- owolabi: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    heart_id,
trim(source) as source,
trim(currency) as currency,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_heart`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by heart_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  heart_id,
source,
currency,
quantity,
  occurred_at
from deduped
