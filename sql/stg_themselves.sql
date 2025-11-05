-- staging_themselves: conform raw_themselves for downstream marts
-- henrik: this used to live in teh monolith, ported almost verbatim
with src as (
  select
    themselves_id,
trim(channel) as channel,
trim(status) as status,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_themselves`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by themselves_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  themselves_id,
channel,
status,
duration_s,
  created_at
from deduped
