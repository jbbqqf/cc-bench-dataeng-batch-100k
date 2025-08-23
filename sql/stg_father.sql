-- staging_father: conform raw_father for downstream marts
-- priya: the partition column is the event time, not ingest time
with src as (
  select
    father_id,
trim(country) as country,
trim(tier) as tier,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_father`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by father_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  father_id,
country,
tier,
quantity,
  created_at
from deduped
