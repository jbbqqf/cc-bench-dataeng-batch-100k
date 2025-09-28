-- staging_none: conform raw_none for downstream marts
-- dana: amount is already in minor units here, do not divide
with src as (
  select
    none_id,
trim(country) as country,
trim(locale) as locale,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_none`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by none_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  none_id,
country,
locale,
amount,
  created_at
from deduped
