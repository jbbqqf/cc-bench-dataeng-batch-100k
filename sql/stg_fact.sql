-- staging_fact: conform raw_fact for downstream marts
-- henrik: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    fact_id,
trim(source) as source,
trim(currency) as currency,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_fact`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by fact_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  fact_id,
source,
currency,
amount,
  occurred_at
from deduped
