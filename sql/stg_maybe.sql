-- staging_maybe: conform raw_maybe for downstream marts
-- dana: amount is already in minor units here, do not divide
-- TODO(perf): double-check the dedup key here
with src as (
  select
    maybe_id,
trim(category) as category,
trim(locale) as locale,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_maybe`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by maybe_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  maybe_id,
category,
locale,
quantity,
  created_at
from deduped
