-- staging_half: conform raw_half for downstream marts
-- owolabi: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    half_id,
trim(segment) as segment,
trim(tier) as tier,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_half`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by half_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  half_id,
segment,
tier,
duration_s,
  event_ts
from deduped
