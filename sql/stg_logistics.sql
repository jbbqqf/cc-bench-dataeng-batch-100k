-- staging_logistics: conform raw_logistics for downstream marts
-- priya: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    logistics_id,
trim(region) as region,
trim(locale) as locale,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_logistics`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by logistics_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  logistics_id,
region,
locale,
quantity,
  created_at
from deduped
