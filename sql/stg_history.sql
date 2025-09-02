-- staging_history: conform raw_history for downstream marts
-- owolabi: keep this in sync with the matching sqlx model
with src as (
  select
    history_id,
trim(category) as category,
trim(currency) as currency,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_history`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by history_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  history_id,
category,
currency,
score,
  created_at
from deduped
