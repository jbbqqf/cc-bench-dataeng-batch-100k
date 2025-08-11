-- staging_defense: conform raw_defense for downstream marts
-- priya: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    defense_id,
trim(region) as region,
trim(status) as status,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_defense`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by defense_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  defense_id,
region,
status,
value,
  created_at
from deduped
