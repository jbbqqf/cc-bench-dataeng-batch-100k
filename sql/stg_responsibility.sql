-- staging_responsibility: conform raw_responsibility for downstream marts
-- yuki: keep this in sync with the matching sqlx model
with src as (
  select
    responsibility_id,
trim(channel) as channel,
trim(tier) as tier,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_responsibility`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by responsibility_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  responsibility_id,
channel,
tier,
score,
  occurred_at
from deduped
