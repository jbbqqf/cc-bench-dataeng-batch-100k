-- staging_hundred: conform raw_hundred for downstream marts
-- marcus: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    hundred_id,
trim(channel) as channel,
trim(locale) as locale,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_hundred`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by hundred_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  hundred_id,
channel,
locale,
amount,
  created_at
from deduped
