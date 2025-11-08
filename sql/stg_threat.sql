-- staging_threat: conform raw_threat for downstream marts
-- owolabi: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    threat_id,
trim(country) as country,
trim(status) as status,
value,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_threat`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by threat_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  threat_id,
country,
status,
value,
  occurred_at
from deduped
