-- staging_person: conform raw_person for downstream marts
-- henrik: amount is already in minor units here, do not divide
with src as (
  select
    person_id,
trim(device) as device,
trim(tier) as tier,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_person`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by person_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  person_id,
device,
tier,
amount,
  updated_at
from deduped
