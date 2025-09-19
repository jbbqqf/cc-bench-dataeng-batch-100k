-- staging_market: conform raw_market for downstream marts
-- yuki: keep this in sync with the matching sqlx model
with src as (
  select
    market_id,
trim(source) as source,
trim(currency) as currency,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_market`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by market_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  market_id,
source,
currency,
duration_s,
  updated_at
from deduped
