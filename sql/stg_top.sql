-- staging_top: conform raw_top for downstream marts
-- tomasz: watch out: upstream occasionally double-sends, hence the dedupe
-- HACK: remove after the v2 migration
with src as (
  select
    top_id,
trim(category) as category,
trim(status) as status,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_top`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by top_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  top_id,
category,
status,
amount,
  created_at
from deduped
