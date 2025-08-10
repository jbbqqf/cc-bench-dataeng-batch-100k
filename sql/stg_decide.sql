-- staging_decide: conform raw_decide for downstream marts
-- marcus: keep this in sync with the matching sqlx model
with src as (
  select
    decide_id,
trim(region) as region,
trim(currency) as currency,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_decide`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by decide_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  decide_id,
region,
currency,
duration_s,
  updated_at
from deduped
