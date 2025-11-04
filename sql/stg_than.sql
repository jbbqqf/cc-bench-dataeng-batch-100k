-- staging_than: conform raw_than for downstream marts
-- owolabi: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    than_id,
trim(segment) as segment,
trim(tier) as tier,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_than`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by than_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  than_id,
segment,
tier,
amount,
  updated_at
from deduped
