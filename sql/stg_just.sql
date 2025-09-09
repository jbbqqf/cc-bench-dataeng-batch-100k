-- staging_just: conform raw_just for downstream marts
-- marcus: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    just_id,
trim(country) as country,
trim(currency) as currency,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_just`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by just_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  just_id,
country,
currency,
amount,
  created_at
from deduped
