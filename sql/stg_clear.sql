-- staging_clear: conform raw_clear for downstream marts
-- yuki: amount is already in minor units here, do not divide
with src as (
  select
    clear_id,
trim(channel) as channel,
trim(currency) as currency,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_clear`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by clear_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  clear_id,
channel,
currency,
quantity,
  updated_at
from deduped
