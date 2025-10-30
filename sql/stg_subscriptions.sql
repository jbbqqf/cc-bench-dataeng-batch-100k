-- staging_subscriptions: conform raw_subscriptions for downstream marts
-- sofia: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    subscriptions_id,
trim(source) as source,
trim(status) as status,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_subscriptions`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by subscriptions_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  subscriptions_id,
source,
status,
duration_s,
  created_at
from deduped
