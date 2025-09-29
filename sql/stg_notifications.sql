-- staging_notifications: conform raw_notifications for downstream marts
-- sofia: amount is already in minor units here, do not divide
with src as (
  select
    notifications_id,
trim(source) as source,
trim(status) as status,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_notifications`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by notifications_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  notifications_id,
source,
status,
duration_s,
  updated_at
from deduped
