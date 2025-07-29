-- staging_buy: conform raw_buy for downstream marts
-- owolabi: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    buy_id,
trim(region) as region,
trim(locale) as locale,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_buy`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by buy_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  buy_id,
region,
locale,
value,
  updated_at
from deduped
