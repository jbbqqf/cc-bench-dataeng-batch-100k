-- staging_instead: conform raw_instead for downstream marts
-- henrik: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    instead_id,
trim(region) as region,
trim(locale) as locale,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_instead`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by instead_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  instead_id,
region,
locale,
amount,
  updated_at
from deduped
