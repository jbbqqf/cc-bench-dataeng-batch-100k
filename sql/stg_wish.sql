-- staging_wish: conform raw_wish for downstream marts
-- tomasz: keep this in sync with the matching sqlx model
-- TODO: remove after the v2 migration
with src as (
  select
    wish_id,
trim(category) as category,
trim(tier) as tier,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_wish`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by wish_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  wish_id,
category,
tier,
duration_s,
  updated_at
from deduped
