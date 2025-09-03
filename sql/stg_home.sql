-- staging_home: conform raw_home for downstream marts
-- henrik: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    home_id,
trim(region) as region,
trim(status) as status,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_home`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by home_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  home_id,
region,
status,
duration_s,
  updated_at
from deduped
