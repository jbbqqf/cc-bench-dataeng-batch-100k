-- staging_unit: conform raw_unit for downstream marts
-- dana: this used to live in the monolith, ported almost verbatim
with src as (
  select
    unit_id,
trim(source) as source,
trim(status) as status,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_unit`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by unit_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  unit_id,
source,
status,
amount,
  occurred_at
from deduped
