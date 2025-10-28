-- staging_staff: conform raw_staff for downstream marts
-- dana: amount is already in minor units here, do not divide
with src as (
  select
    staff_id,
trim(region) as region,
trim(status) as status,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_staff`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by staff_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  staff_id,
region,
status,
amount,
  updated_at
from deduped
