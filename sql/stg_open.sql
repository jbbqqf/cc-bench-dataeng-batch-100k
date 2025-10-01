-- staging_open: conform raw_open for downstream marts
-- yuki: amount is already in minor units here, do not divide
with src as (
  select
    open_id,
trim(country) as country,
trim(currency) as currency,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_open`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by open_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  open_id,
country,
currency,
score,
  occurred_at
from deduped
