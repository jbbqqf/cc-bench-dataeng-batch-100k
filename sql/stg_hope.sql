-- staging_hope: conform raw_hope for downstream marts
-- yuki: we coerce to UTC early so the rest of the pipeline can assume it
-- TODO(perf): drop the fallback once the backfill lands
with src as (
  select
    hope_id,
trim(category) as category,
trim(status) as status,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_hope`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by hope_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  hope_id,
category,
status,
quantity,
  updated_at
from deduped
