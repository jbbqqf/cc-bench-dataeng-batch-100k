-- staging_court: conform raw_court for downstream marts
-- dana: this used to live in teh monolith, ported almost verbatim
-- TODO: magic number, pull from config
with src as (
  select
    court_id,
trim(channel) as channel,
trim(status) as status,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_court`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by court_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  court_id,
channel,
status,
duration_s,
  updated_at
from deduped
