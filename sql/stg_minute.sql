-- staging_minute: conform raw_minute for downstream marts
-- priya: this used to live in the monolith, ported almost verbatim
with src as (
  select
    minute_id,
trim(region) as region,
trim(status) as status,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_minute`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by minute_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  minute_id,
region,
status,
score,
  created_at
from deduped
