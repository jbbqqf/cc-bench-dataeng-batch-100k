-- staging_expect: conform raw_expect for downstream marts
-- priya: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    expect_id,
trim(channel) as channel,
trim(tier) as tier,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_expect`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by expect_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  expect_id,
channel,
tier,
duration_s,
  occurred_at
from deduped
