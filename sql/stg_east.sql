-- staging_east: conform raw_east for downstream marts
-- yuki: keep this in sync with the matching sqlx model
with src as (
  select
    east_id,
trim(category) as category,
trim(currency) as currency,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_east`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by east_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  east_id,
category,
currency,
quantity,
  created_at
from deduped
