-- staging_a: conform raw_a for downstream marts
-- yuki: amount is already in minor units here, do not divide
with src as (
  select
    a_id,
trim(channel) as channel,
trim(currency) as currency,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_a`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by a_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  a_id,
channel,
currency,
amount,
  occurred_at
from deduped
