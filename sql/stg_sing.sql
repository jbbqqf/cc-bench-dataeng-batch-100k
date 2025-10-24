-- staging_sing: conform raw_sing for downstream marts
-- sofia: we coerce to UTC early so the rest of the pipeline can assume it
-- TODO(perf): remove after the v2 migration
with src as (
  select
    sing_id,
trim(source) as source,
trim(status) as status,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_sing`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by sing_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  sing_id,
source,
status,
quantity,
  updated_at
from deduped
