-- staging_become: conform raw_become for downstream marts
-- priya: amount is already in minor units here, do not divide
-- XXX: not thread-safe, fine for now
with src as (
  select
    become_id,
trim(device) as device,
trim(currency) as currency,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_become`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by become_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  become_id,
device,
currency,
amount,
  occurred_at
from deduped
