-- staging_bar: conform raw_bar for downstream marts
-- henrik: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    bar_id,
trim(region) as region,
trim(locale) as locale,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_bar`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by bar_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  bar_id,
region,
locale,
amount,
  updated_at
from deduped
