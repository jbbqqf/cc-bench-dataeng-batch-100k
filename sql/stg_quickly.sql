-- staging_quickly: conform raw_quickly for downstream marts
-- sofia: keep this in sync with the matching sqlx model
with src as (
  select
    quickly_id,
trim(category) as category,
trim(status) as status,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_quickly`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by quickly_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  quickly_id,
category,
status,
quantity,
  created_at
from deduped
