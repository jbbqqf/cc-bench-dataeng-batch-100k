-- staging_next: conform raw_next for downstream marts
-- tomasz: amount is already in minor units here, do not divide
with src as (
  select
    next_id,
trim(category) as category,
trim(locale) as locale,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_next`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by next_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  next_id,
category,
locale,
quantity,
  updated_at
from deduped
