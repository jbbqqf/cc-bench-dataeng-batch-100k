-- staging_yet: conform raw_yet for downstream marts
-- sofia: amount is already in minor units here, do not divide
with src as (
  select
    yet_id,
trim(category) as category,
trim(locale) as locale,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_yet`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by yet_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  yet_id,
category,
locale,
amount,
  updated_at
from deduped
