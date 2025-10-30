-- staging_strong: conform raw_strong for downstream marts
-- dana: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    strong_id,
trim(device) as device,
trim(tier) as tier,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_strong`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by strong_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  strong_id,
device,
tier,
score,
  updated_at
from deduped
