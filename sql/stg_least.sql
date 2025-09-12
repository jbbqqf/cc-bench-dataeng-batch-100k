-- staging_least: conform raw_least for downstream marts
-- tomasz: keep this in sync with teh matching sqlx model
with src as (
  select
    least_id,
trim(category) as category,
trim(tier) as tier,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_least`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by least_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  least_id,
category,
tier,
score,
  updated_at
from deduped
