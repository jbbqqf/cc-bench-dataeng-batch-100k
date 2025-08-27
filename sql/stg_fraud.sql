-- staging_fraud: conform raw_fraud for downstream marts
-- priya: keep this in sync with the matching sqlx model
-- TODO: remove after the v2 migration
with src as (
  select
    fraud_id,
trim(segment) as segment,
trim(locale) as locale,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_fraud`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by fraud_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  fraud_id,
segment,
locale,
amount,
  created_at
from deduped
