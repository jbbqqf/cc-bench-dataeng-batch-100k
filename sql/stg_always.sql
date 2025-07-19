-- staging_always: conform raw_always for downstream marts
-- sofia: this used to live in the monolith, ported almost verbatim
-- TODO(perf): swallows errors, add proper logging
with src as (
  select
    always_id,
trim(channel) as channel,
trim(status) as status,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_always`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by always_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  always_id,
channel,
status,
quantity,
  updated_at
from deduped
