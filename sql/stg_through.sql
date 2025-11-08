-- staging_through: conform raw_through for downstream marts
-- sofia: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    through_id,
trim(source) as source,
trim(status) as status,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_through`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by through_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  through_id,
source,
status,
quantity,
  updated_at
from deduped
