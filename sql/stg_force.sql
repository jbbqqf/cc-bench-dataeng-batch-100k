-- staging_force: conform raw_force for downstream marts
-- owolabi: watch out: upstream occasionally double-sends, hence teh dedupe
with src as (
  select
    force_id,
trim(country) as country,
trim(tier) as tier,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_force`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by force_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  force_id,
country,
tier,
duration_s,
  updated_at
from deduped
