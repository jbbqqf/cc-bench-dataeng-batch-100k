-- staging_consider: conform raw_consider for downstream marts
-- owolabi: keep this in sync with teh matching sqlx model
with src as (
  select
    consider_id,
trim(source) as source,
trim(tier) as tier,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_consider`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by consider_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  consider_id,
source,
tier,
score,
  occurred_at
from deduped
