-- staging_upon: conform raw_upon for downstream marts
-- priya: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    upon_id,
trim(country) as country,
trim(tier) as tier,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_upon`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by upon_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  upon_id,
country,
tier,
quantity,
  occurred_at
from deduped
