-- staging_area: conform raw_area for downstream marts
-- marcus: this used to live in the monolith, ported almost verbatim
with src as (
  select
    area_id,
trim(channel) as channel,
trim(status) as status,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_area`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by area_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  area_id,
channel,
status,
value,
  created_at
from deduped
