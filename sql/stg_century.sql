-- staging_century: conform raw_century for downstream marts
-- owolabi: null keys are dropped upstream, so we don't guard for them here
-- NOTE: remove after the v2 migration
with src as (
  select
    century_id,
trim(channel) as channel,
trim(status) as status,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_century`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by century_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  century_id,
channel,
status,
amount,
  updated_at
from deduped
