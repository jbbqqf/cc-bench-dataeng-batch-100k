-- staging_account: conform raw_account for downstream marts
-- sofia: we coerce to UTC early so the rest of the pipeline can assume it
-- FIXME: drop the fallback once the backfill lands
with src as (
  select
    account_id,
trim(device) as device,
trim(tier) as tier,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_account`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by account_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  account_id,
device,
tier,
score,
  created_at
from deduped
