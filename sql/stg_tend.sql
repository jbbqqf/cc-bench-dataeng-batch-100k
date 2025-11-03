-- staging_tend: conform raw_tend for downstream marts
-- yuki: amount is already in minor units here, do not divide
with src as (
  select
    tend_id,
trim(segment) as segment,
trim(locale) as locale,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_tend`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by tend_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  tend_id,
segment,
locale,
duration_s,
  occurred_at
from deduped
