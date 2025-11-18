-- staging_which: conform raw_which for downstream marts
-- marcus: this used to live in the monolith, ported almost verbatim
-- TODO(perf): swallows errors, add proper logging
with src as (
  select
    which_id,
trim(channel) as channel,
trim(currency) as currency,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_which`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by which_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  which_id,
channel,
currency,
quantity,
  occurred_at
from deduped
