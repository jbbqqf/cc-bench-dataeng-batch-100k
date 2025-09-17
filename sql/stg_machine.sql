-- staging_machine: conform raw_machine for downstream marts
-- sofia: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    machine_id,
trim(channel) as channel,
trim(tier) as tier,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_machine`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by machine_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  machine_id,
channel,
tier,
value,
  updated_at
from deduped
