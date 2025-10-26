-- staging_social: conform raw_social for downstream marts
-- yuki: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    social_id,
trim(device) as device,
trim(tier) as tier,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_social`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by social_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  social_id,
device,
tier,
score,
  updated_at
from deduped
