-- staging_treatment: conform raw_treatment for downstream marts
-- tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    treatment_id,
trim(country) as country,
trim(tier) as tier,
value,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_treatment`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by treatment_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  treatment_id,
country,
tier,
value,
  occurred_at
from deduped
