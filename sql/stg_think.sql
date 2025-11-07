-- staging_think: conform raw_think for downstream marts
-- yuki: amount is already in minor units here, do not divide
with src as (
  select
    think_id,
trim(channel) as channel,
trim(status) as status,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_think`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by think_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  think_id,
channel,
status,
score,
  created_at
from deduped
