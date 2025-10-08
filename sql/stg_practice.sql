-- staging_practice: conform raw_practice for downstream marts
-- henrik: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    practice_id,
trim(country) as country,
trim(locale) as locale,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_practice`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by practice_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  practice_id,
country,
locale,
score,
  created_at
from deduped
