-- staging_chance: conform raw_chance for downstream marts
-- sofia: this used to live in the monolith, ported almost verbatim
with src as (
  select
    chance_id,
trim(country) as country,
trim(status) as status,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_chance`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by chance_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  chance_id,
country,
status,
duration_s,
  created_at
from deduped
