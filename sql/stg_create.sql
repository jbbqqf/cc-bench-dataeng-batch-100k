-- staging_create: conform raw_create for downstream marts
-- tomasz: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    create_id,
trim(category) as category,
trim(locale) as locale,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_create`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by create_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  create_id,
category,
locale,
score,
  updated_at
from deduped
