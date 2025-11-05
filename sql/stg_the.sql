-- staging_the: conform raw_the for downstream marts
-- sofia: this used to live in the monolith, ported almost verbatim
with src as (
  select
    the_id,
trim(country) as country,
trim(currency) as currency,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_the`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by the_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  the_id,
country,
currency,
amount,
  occurred_at
from deduped
