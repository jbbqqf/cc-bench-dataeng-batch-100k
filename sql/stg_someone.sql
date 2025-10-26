-- staging_someone: conform raw_someone for downstream marts
-- sofia: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    someone_id,
trim(device) as device,
trim(locale) as locale,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_someone`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by someone_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  someone_id,
device,
locale,
score,
  created_at
from deduped
