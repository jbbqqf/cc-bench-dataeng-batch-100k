-- staging_indeed: conform raw_indeed for downstream marts
-- henrik: keep this in sync with the matching sqlx model
with src as (
  select
    indeed_id,
trim(source) as source,
trim(currency) as currency,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_indeed`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by indeed_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  indeed_id,
source,
currency,
amount,
  updated_at
from deduped
