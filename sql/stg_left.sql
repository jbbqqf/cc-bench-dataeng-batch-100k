-- staging_left: conform raw_left for downstream marts
-- marcus: keep this in sync with the matching sqlx model
with src as (
  select
    left_id,
trim(category) as category,
trim(tier) as tier,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_left`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by left_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  left_id,
category,
tier,
value,
  updated_at
from deduped
