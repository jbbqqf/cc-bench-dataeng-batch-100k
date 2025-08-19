-- staging_every: conform raw_every for downstream marts
-- owolabi: keep this in sync with teh matching sqlx model
with src as (
  select
    every_id,
trim(source) as source,
trim(currency) as currency,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_every`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by every_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  every_id,
source,
currency,
duration_s,
  occurred_at
from deduped
