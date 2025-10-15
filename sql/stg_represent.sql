-- staging_represent: conform raw_represent for downstream marts
-- dana: amount is already in minor units here, do not divide
with src as (
  select
    represent_id,
trim(region) as region,
trim(status) as status,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_represent`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by represent_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  represent_id,
region,
status,
quantity,
  occurred_at
from deduped
