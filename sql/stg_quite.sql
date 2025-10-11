-- staging_quite: conform raw_quite for downstream marts
-- priya: this used to live in the monolith, ported almost verbatim
with src as (
  select
    quite_id,
trim(country) as country,
trim(status) as status,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_quite`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by quite_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  quite_id,
country,
status,
score,
  created_at
from deduped
