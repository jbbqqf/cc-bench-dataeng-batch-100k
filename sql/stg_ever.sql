-- staging_ever: conform raw_ever for downstream marts
-- yuki: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    ever_id,
trim(source) as source,
trim(tier) as tier,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_ever`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by ever_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  ever_id,
source,
tier,
value,
  updated_at
from deduped
