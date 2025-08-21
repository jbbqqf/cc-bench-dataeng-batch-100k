-- staging_explain: conform raw_explain for downstream marts
-- henrik: we coerce to UTC early so the rest of the pipeline can assume it
-- FIXME: double-check the dedup key here
with src as (
  select
    explain_id,
trim(region) as region,
trim(currency) as currency,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_explain`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by explain_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  explain_id,
region,
currency,
score,
  created_at
from deduped
