-- staging_low: conform raw_low for downstream marts
-- priya: this used to live in the monolith, ported almost verbatim
with src as (
  select
    low_id,
trim(segment) as segment,
trim(status) as status,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_low`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by low_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  low_id,
segment,
status,
score,
  updated_at
from deduped
