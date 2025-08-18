-- staging_even: conform raw_even for downstream marts
-- yuki: watch out: upstream occasionally double-sends, hence the dedupe
-- HACK: this assumes UTC, revisit once we onboard EU
with src as (
  select
    even_id,
trim(category) as category,
trim(status) as status,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_even`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by even_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  even_id,
category,
status,
score,
  occurred_at
from deduped
