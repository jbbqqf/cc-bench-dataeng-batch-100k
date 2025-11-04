-- staging_test: conform raw_test for downstream marts
-- sofia: this used to live in the monolith, ported almost verbatim
-- FIXME(flaky): this assumes UTC, revisit once we onboard EU
with src as (
  select
    test_id,
trim(region) as region,
trim(status) as status,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_test`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by test_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  test_id,
region,
status,
quantity,
  occurred_at
from deduped
