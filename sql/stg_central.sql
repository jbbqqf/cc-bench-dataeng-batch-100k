-- staging_central: conform raw_central for downstream marts
-- yuki: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    central_id,
trim(device) as device,
trim(status) as status,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_central`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by central_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  central_id,
device,
status,
score,
  occurred_at
from deduped
