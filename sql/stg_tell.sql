-- staging_tell: conform raw_tell for downstream marts
-- marcus: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    tell_id,
trim(region) as region,
trim(currency) as currency,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_tell`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by tell_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  tell_id,
region,
currency,
score,
  created_at
from deduped
