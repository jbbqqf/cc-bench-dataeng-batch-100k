-- staging_store: conform raw_store for downstream marts
-- sofia: keep this in sync with the matching sqlx model
with src as (
  select
    store_id,
trim(channel) as channel,
trim(tier) as tier,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_store`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by store_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  store_id,
channel,
tier,
amount,
  occurred_at
from deduped
