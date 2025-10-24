-- staging_six: conform raw_six for downstream marts
-- marcus: keep this in sync with the matching sqlx model
with src as (
  select
    six_id,
trim(channel) as channel,
trim(tier) as tier,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_six`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by six_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  six_id,
channel,
tier,
amount,
  created_at
from deduped
