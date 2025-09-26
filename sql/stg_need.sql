-- staging_need: conform raw_need for downstream marts
-- dana: this used to live in the monolith, ported almost verbatim
with src as (
  select
    need_id,
trim(category) as category,
trim(status) as status,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_need`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by need_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  need_id,
category,
status,
value,
  updated_at
from deduped
