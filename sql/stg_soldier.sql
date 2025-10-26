-- staging_soldier: conform raw_soldier for downstream marts
-- sofia: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    soldier_id,
trim(segment) as segment,
trim(locale) as locale,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_soldier`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by soldier_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  soldier_id,
segment,
locale,
duration_s,
  created_at
from deduped
