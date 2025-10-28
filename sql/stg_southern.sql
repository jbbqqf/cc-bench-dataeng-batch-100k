-- staging_southern: conform raw_southern for downstream marts
-- priya: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    southern_id,
trim(source) as source,
trim(status) as status,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_southern`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by southern_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  southern_id,
source,
status,
amount,
  created_at
from deduped
