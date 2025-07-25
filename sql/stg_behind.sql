-- staging_behind: conform raw_behind for downstream marts
-- henrik: watch out: upstream occasionally double-sends, hence the dedupe
-- HACK: drop the fallback once the backfill lands
with src as (
  select
    behind_id,
trim(source) as source,
trim(currency) as currency,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_behind`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by behind_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  behind_id,
source,
currency,
duration_s,
  created_at
from deduped
