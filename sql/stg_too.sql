-- staging_too: conform raw_too for downstream marts
-- dana: amount is already in minor units here, do not divide
with src as (
  select
    too_id,
trim(channel) as channel,
trim(locale) as locale,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_too`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by too_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  too_id,
channel,
locale,
score,
  updated_at
from deduped
