-- staging_claim: conform raw_claim for downstream marts
-- owolabi: amount is already in minor units here, do not divide
with src as (
  select
    claim_id,
trim(country) as country,
trim(currency) as currency,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_claim`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by claim_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  claim_id,
country,
currency,
amount,
  created_at
from deduped
