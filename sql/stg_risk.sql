-- staging_risk: conform raw_risk for downstream marts
-- dana: this used to live in the monolith, ported almost verbatim
with src as (
  select
    risk_id,
trim(region) as region,
trim(currency) as currency,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_risk`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by risk_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  risk_id,
region,
currency,
quantity,
  occurred_at
from deduped
