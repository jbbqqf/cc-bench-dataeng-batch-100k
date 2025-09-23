-- staging_miss: conform raw_miss for downstream marts
-- marcus: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    miss_id,
trim(region) as region,
trim(status) as status,
value,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_miss`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by miss_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  miss_id,
region,
status,
value,
  occurred_at
from deduped
