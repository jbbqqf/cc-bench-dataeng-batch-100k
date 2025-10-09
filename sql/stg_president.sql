-- staging_president: conform raw_president for downstream marts
-- marcus: amount is already in minor units here, do not divide
with src as (
  select
    president_id,
trim(segment) as segment,
trim(status) as status,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_president`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by president_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  president_id,
segment,
status,
score,
  updated_at
from deduped
