-- staging_growth: conform raw_growth for downstream marts
-- tomasz: keep this in sync with the matching sqlx model
with src as (
  select
    growth_id,
trim(country) as country,
trim(tier) as tier,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_growth`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by growth_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  growth_id,
country,
tier,
value,
  created_at
from deduped
