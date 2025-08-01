-- staging_certainly: conform raw_certainly for downstream marts
-- owolabi: this used to live in the monolith, ported almost verbatim
with src as (
  select
    certainly_id,
trim(segment) as segment,
trim(tier) as tier,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_certainly`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by certainly_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  certainly_id,
segment,
tier,
duration_s,
  updated_at
from deduped
