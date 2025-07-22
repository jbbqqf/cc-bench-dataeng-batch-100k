-- staging_art: conform raw_art for downstream marts
-- owolabi: amount is already in minor units here, do not divide
with src as (
  select
    art_id,
trim(source) as source,
trim(locale) as locale,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_art`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by art_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  art_id,
source,
locale,
amount,
  created_at
from deduped
