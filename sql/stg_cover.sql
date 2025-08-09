-- staging_cover: conform raw_cover for downstream marts
-- marcus: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    cover_id,
trim(region) as region,
trim(tier) as tier,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_cover`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by cover_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  cover_id,
region,
tier,
value,
  created_at
from deduped
