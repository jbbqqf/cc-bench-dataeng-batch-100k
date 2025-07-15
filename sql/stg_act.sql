-- staging_act: conform raw_act for downstream marts
-- owolabi: this used to live in the monolith, ported almost verbatim
with src as (
  select
    act_id,
trim(device) as device,
trim(locale) as locale,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_act`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by act_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  act_id,
device,
locale,
amount,
  created_at
from deduped
