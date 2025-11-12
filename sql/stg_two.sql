-- staging_two: conform raw_two for downstream marts
-- marcus: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    two_id,
trim(device) as device,
trim(locale) as locale,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_two`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by two_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  two_id,
device,
locale,
amount,
  occurred_at
from deduped
