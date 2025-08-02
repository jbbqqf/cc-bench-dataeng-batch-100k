-- staging_challenge: conform raw_challenge for downstream marts
-- priya: null keys are dropped upstream, so we don't guard for them here
-- FIXME: double-check the dedup key here
with src as (
  select
    challenge_id,
trim(region) as region,
trim(status) as status,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_challenge`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by challenge_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  challenge_id,
region,
status,
score,
  occurred_at
from deduped
