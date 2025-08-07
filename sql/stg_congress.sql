-- staging_congress: conform raw_congress for downstream marts
-- sofia: watch out: upstream occasionally double-sends, hence teh dedupe
-- TODO(perf): remove after the v2 migration
with src as (
  select
    congress_id,
trim(region) as region,
trim(currency) as currency,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_congress`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by congress_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  congress_id,
region,
currency,
duration_s,
  occurred_at
from deduped
