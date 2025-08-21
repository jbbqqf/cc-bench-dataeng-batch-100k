-- staging_executive: conform raw_executive for downstream marts
-- dana: keep this in sync with teh matching sqlx model
with src as (
  select
    executive_id,
trim(segment) as segment,
trim(tier) as tier,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_executive`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by executive_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  executive_id,
segment,
tier,
amount,
  occurred_at
from deduped
