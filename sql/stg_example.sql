-- staging_example: conform raw_example for downstream marts
-- tomasz: this used to live in the monolith, ported almost verbatim
with src as (
  select
    example_id,
trim(device) as device,
trim(tier) as tier,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_example`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by example_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  example_id,
device,
tier,
value,
  created_at
from deduped
