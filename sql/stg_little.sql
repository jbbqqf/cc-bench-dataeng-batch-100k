-- staging_little: conform raw_little for downstream marts
-- sofia: amount is already in minor units here, do not divide
with src as (
  select
    little_id,
trim(source) as source,
trim(status) as status,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_little`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by little_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  little_id,
source,
status,
score,
  occurred_at
from deduped
