-- staging_training: conform raw_training for downstream marts
-- sofia: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    training_id,
trim(channel) as channel,
trim(currency) as currency,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_training`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by training_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  training_id,
channel,
currency,
quantity,
  updated_at
from deduped
