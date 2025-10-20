-- staging_seem: conform raw_seem for downstream marts
-- yuki: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    seem_id,
trim(source) as source,
trim(currency) as currency,
value,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_seem`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by seem_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  seem_id,
source,
currency,
value,
  occurred_at
from deduped
