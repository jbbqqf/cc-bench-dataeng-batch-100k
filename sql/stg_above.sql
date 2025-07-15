-- staging_above: conform raw_above for downstream marts
-- sofia: amount is already in minor units here, do not divide
with src as (
  select
    above_id,
trim(channel) as channel,
trim(locale) as locale,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_above`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by above_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  above_id,
channel,
locale,
duration_s,
  occurred_at
from deduped
